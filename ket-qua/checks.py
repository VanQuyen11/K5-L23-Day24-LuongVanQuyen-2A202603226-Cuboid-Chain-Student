import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
FRAME_RE = re.compile(r"s(\d{2})f(\d{2})")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
VEHICLE = frozenset({"Car", "Truck", "Bus"})
VRU = frozenset({"Cyclist", "Pedestrian"})
OUTPUT_FIELDS = ("frame", "box_id", "ma_loi", "luat", "evidence")
UNCERTAIN_SCOPE = "UNCERTAIN_SCOPE"


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return np.abs(c * dx + s * dy), np.abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (np.abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground


def class_group(cls):
    if cls in VEHICLE:
        return "Vehicle", 50.0
    if cls in VRU:
        return "Vulnerable_road_user", 40.0
    return None, None


def box_range(box):
    return math.hypot(box["x"], box["y"])


def box_corners_xy(box):
    hx, hy = box["l"] / 2.0, box["w"] / 2.0
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    corners = []
    for px, py in ((hx, -hy), (hx, hy), (-hx, hy), (-hx, -hy)):
        corners.append((box["x"] + c * px - s * py, box["y"] + s * px + c * py))
    return corners


def polygon_area(poly):
    if len(poly) < 3:
        return 0.0
    total = 0.0
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % len(poly)]
        total += x1 * y2 - x2 * y1
    return abs(total) * 0.5


def clip_polygon(subject, clip):
    def inside(p, a, b):
        return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) >= -1e-9

    def intersect(p1, p2, a, b):
        dc = (a[0] - b[0], a[1] - b[1])
        dp = (p1[0] - p2[0], p1[1] - p2[1])
        n1 = a[0] * b[1] - a[1] * b[0]
        n2 = p1[0] * p2[1] - p1[1] * p2[0]
        denom = dc[0] * dp[1] - dc[1] * dp[0]
        if abs(denom) < 1e-12:
            return p2
        return ((n1 * dp[0] - n2 * dc[0]) / denom,
                (n1 * dp[1] - n2 * dc[1]) / denom)

    output = list(subject)
    for i in range(len(clip)):
        a = clip[i]
        b = clip[(i + 1) % len(clip)]
        inp = output
        output = []
        if not inp:
            break
        s = inp[-1]
        for e in inp:
            if inside(e, a, b):
                if not inside(s, a, b):
                    output.append(intersect(s, e, a, b))
                output.append(e)
            elif inside(s, a, b):
                output.append(intersect(s, e, a, b))
            s = e
    return output


def bev_iou(box_a, box_b):
    inter = polygon_area(clip_polygon(box_corners_xy(box_a), box_corners_xy(box_b)))
    if inter <= 0.0:
        return 0.0
    union = box_a["l"] * box_a["w"] + box_b["l"] * box_b["w"] - inter
    return inter / union if union > 0.0 else 0.0


def vertical_overlap(box_a, box_b):
    top = min(box_a["z"] + box_a["h"] / 2.0, box_b["z"] + box_b["h"] / 2.0)
    bottom = max(box_a["z"] - box_a["h"] / 2.0, box_b["z"] - box_b["h"] / 2.0)
    return top - bottom


def rule_scope(box, ctx):
    group, limit = class_group(box["cls"])
    if limit is None:
        return []
    distance = box_range(box)
    if distance > limit:
        return [(UNCERTAIN_SCOPE, f"candidate range={distance:.2f} limit={limit:.1f} group={group}")]
    return []


def rule_boundary(box, ctx):
    group, limit = class_group(box["cls"])
    if limit is None:
        return []
    distance = box_range(box)
    if limit - 2.0 <= distance <= limit:
        return [(UNCERTAIN_SCOPE, f"candidate range={distance:.2f} limit={limit:.1f} margin=2.0 group={group}")]
    return []


def rule_size(box, ctx):
    bounds = SIZES[box["cls"]]
    problems = []
    for axis, (low, high) in zip(("l", "w", "h"), bounds):
        lo, hi = low * 0.85, high * 1.15
        value = box[axis]
        if not lo <= value <= hi:
            problems.append(f"{axis}={value:.3f} outside [{lo:.3f},{hi:.3f}]")
    return [("E3", f"candidate {'; '.join(problems)}")] if problems else []


def rule_points(box, ctx):
    minimum = 4 if box["cls"] in VRU else 5
    count = int(len(ctx.points_in_box(box)))
    if count < minimum:
        return [("E6", f"candidate points={count} min={minimum} class={box['cls']}")]
    return []


def rule_ground(box, ctx):
    ground = ctx.ground_z(box)
    if ground is None:
        return []
    bottom = box["z"] - box["h"] / 2.0
    delta = bottom - ground
    if abs(delta) > 0.30:
        return [("E2", f"candidate bottom={bottom:.3f} ground={ground:.3f} delta={delta:.3f} tol=0.300")]
    return []


def rule_duplicate(box, ctx):
    flags = []
    for other in ctx.boxes:
        if other["id"] == box["id"]:
            continue
        iou = bev_iou(box, other)
        if iou <= 0.60:
            continue
        overlap = vertical_overlap(box, other)
        if overlap > 0.0:
            flags.append(("E6", f"candidate other_id={other['id']} beviou={iou:.3f} z_overlap={overlap:.3f}"))
    return flags


def rule_occluded(box, ctx):
    value = box["occluded"]
    if value not in (0.0, 1.0):
        return [("E8", f"candidate occluded={value:g} not_in=0,1")]
    return []


RULES = (
    ("R_SCOPE", rule_scope),
    ("R_BOUNDARY", rule_boundary),
    ("R_SIZE", rule_size),
    ("R_POINTS", rule_points),
    ("R_GROUND", rule_ground),
    ("R_DUPLICATE", rule_duplicate),
    ("R_OCCLUDED", rule_occluded),
)


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle, strict=True)
        header = reader.fieldnames or []
        if len(header) != len(set(header)) or not set(FIELDS) <= set(header):
            raise ValueError(f"{path}: missing or duplicate snapshot columns")
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{path}:{reader.line_num}: column count does not match header")
            frame = (row["frame"] or "").strip()
            ident = (row["id"] or "").strip()
            if FRAME_RE.fullmatch(frame) is None:
                raise ValueError(f"{path}:{reader.line_num}: invalid frame {frame!r}")
            cls = (row["class"] or "").strip()
            if cls not in SIZES:
                raise ValueError(f"{path}:{reader.line_num}: unsupported class {cls!r}")
            key = frame, ident
            if not ident or key in seen:
                raise ValueError(f"{path}:{reader.line_num}: empty or duplicate id")
            try:
                values = {name: float(row[name]) for name in ("x", "y", "z", "l", "w", "h", "yaw")}
                occluded = float(row["occluded"])
            except (TypeError, ValueError) as error:
                raise ValueError(f"{path}:{reader.line_num}: non-numeric field") from error
            if not all(math.isfinite(value) for value in values.values()) or not math.isfinite(occluded):
                raise ValueError(f"{path}:{reader.line_num}: non-finite field")
            if min(values["l"], values["w"], values["h"]) <= 0.0:
                raise ValueError(f"{path}:{reader.line_num}: non-positive dimensions")
            seen.add(key)
            boxes.setdefault(frame, []).append(dict(values, frame=frame, id=ident, cls=cls, occluded=occluded))
    return boxes


def load_points(data_dir, frame):
    match = FRAME_RE.fullmatch(frame)
    if match is None or not data_dir.is_dir():
        raise ValueError(f"missing reference data for frame {frame!r}")
    seq, idx = match.groups()
    seq_dir = data_dir / f"sequence_{seq}"
    lidar_dir = seq_dir / "lidar"
    if not lidar_dir.is_dir():
        raise ValueError(f"missing reference lidar directory {lidar_dir}")
    files = sorted(lidar_dir.glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"missing reference BIN for frame {frame}")
    path = files[int(idx)]
    if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: invalid BIN size")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(OUTPUT_FIELDS)
    writer.writerows(flags)


def id_sort_key(ident):
    try:
        return 0, int(ident)
    except (TypeError, ValueError):
        return 1, str(ident)


def main():
    parser = argparse.ArgumentParser(description="Flag snapshot cuboids for review.")
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    try:
        boxes = load_snapshot(args.snapshot)
        loaded = {}
        flags = []
        for frame in sorted(boxes):
            points = load_points(args.data_vf, frame)
            loaded[frame] = points
            ctx = Context(points, boxes[frame])
            for box in boxes[frame]:
                for label, rule in RULES:
                    for code, evidence in rule(box, ctx):
                        flags.append((frame, box["id"], code, label, evidence))
        flags.sort(key=lambda row: (row[0], id_sort_key(row[1]), row[2], row[3]))
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    by_rule = {}
    for row in flags:
        by_rule[row[3]] = by_rule.get(row[3], 0) + 1
    summary = {
        "cuboid": sum(len(rows) for rows in boxes.values()),
        "frames": len(loaded),
        "candidate_flags": len(flags),
        "by_rule": dict(sorted(by_rule.items())),
    }
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
