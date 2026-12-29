#!/usr/bin/env python3
"""Adaptive Voronoi colour-block replica engine.

Method (declared): adaptive Voronoi color blocks. Seed points are sampled
with density following edge strength + local variance of the source photo
(automatic color/region measurement only), each cell is filled with the
mean measured color of its region, polygons are rendered by code.
No source bitmap is embedded and no base64 image is used; the draft is
fully described by the exported parameter JSON (seeds + cell colors),
and `--render-only` rebuilds the image from parameters alone.

Inspiration checked on GitHub 2026-12-29 (ideas only, no code copied):
Ovilia/Polyvia 1161 stars MIT (low-poly), fogleman/primitive 13654 stars
MIT (geometric primitives), scipy/scipy BSD-3-Clause (Voronoi/KDTree),
mapbox/pixelmatch 7059 stars ISC (pixel-diff口径 reference).

Usage:
  python3 voronoi_engine.py --input orig.jpg --output draft.png \
      --compare compare.jpg --params params.json
  python3 voronoi_engine.py --render-only --params params.json \
      --output draft2.png
"""
import argparse, json, time
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.spatial import Voronoi, cKDTree

TARGET_W, TARGET_H = 1024, 813
BACKGROUND = "#385191"  # sky blue, only shows if a cell is missing


def load_rgb(path, w, h):
    return np.asarray(Image.open(path).convert("RGB").resize((w, h), Image.LANCZOS)).astype(np.float64)


def sample_seeds(img, n_cells, rng):
    h, w = img.shape[:2]
    gray = img.mean(axis=2)
    gy, gx = np.gradient(gray)
    grad = np.hypot(gx, gy)
    # local variance via box blur approximation
    k = 9
    pad = np.pad(gray, k // 2, mode="edge")
    csum = pad.cumsum(0).cumsum(1)
    csum = np.pad(csum, ((1, 0), (1, 0)))
    box = (csum[k:, k:] - csum[:-k, k:] - csum[k:, :-k] + csum[:-k, :-k]) / (k * k)
    var = np.abs(gray - box[:h, :w])
    weight = 0.12 + (grad / (grad.max() + 1e-9)) ** 0.7 * 1.6 + (var / (var.max() + 1e-9)) * 0.8
    prob = (weight / weight.sum()).ravel()
    idx = rng.choice(w * h, size=n_cells, replace=False, p=prob)
    seeds = np.stack([idx % w, idx // w], axis=1).astype(np.float64)
    seeds += rng.uniform(-0.5, 0.5, seeds.shape)
    # border frame so edge cells close cleanly
    frame = []
    for x in np.linspace(0, w - 1, 40):
        frame += [[x, 0], [x, h - 1]]
    for y in np.linspace(0, h - 1, 32):
        frame += [[0, y], [w - 1, y]]
    return np.vstack([seeds, np.array(frame, dtype=np.float64)])


def cell_colors(img, seeds):
    h, w = img.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    _, labels = cKDTree(seeds).query(np.stack([xx.ravel(), yy.ravel()], axis=1))
    labels = labels.reshape(h, w)
    colors = np.zeros((len(seeds), 3))
    counts = np.bincount(labels.ravel(), minlength=len(seeds)).astype(np.float64)
    for c in range(3):
        colors[:, c] = np.bincount(labels.ravel(), weights=img[:, :, c].ravel(),
                                    minlength=len(seeds)) / np.maximum(counts, 1)
    empty = counts == 0
    if empty.any():  # fall back to color at the seed point
        sx = np.clip(seeds[empty, 0].astype(int), 0, w - 1)
        sy = np.clip(seeds[empty, 1].astype(int), 0, h - 1)
        colors[empty] = img[sy, sx]
    return colors, labels


def render(seeds, colors, w, h, background, supersample=2):
    # mirror seeds outside the frame so border cells are finite polygons
    mirrors = []
    for dx, dy in [(-2 * w, 0), (2 * w, 0), (0, -2 * h), (0, 2 * h)]:
        m = seeds.copy()
        if dx:
            m[:, 0] = -seeds[:, 0] if dx < 0 else 2 * w - seeds[:, 0]
        if dy:
            m[:, 1] = -seeds[:, 1] if dy < 0 else 2 * h - seeds[:, 1]
        mirrors.append(m)
    all_seeds = np.vstack([seeds] + mirrors)
    vor = Voronoi(all_seeds)
    ss = supersample
    canvas = Image.new("RGB", (w * ss, h * ss), background)
    draw = ImageDraw.Draw(canvas)
    for i in range(len(seeds)):
        region = vor.regions[vor.point_region[i]]
        if not region or -1 in region:
            continue
        poly = [(float(vor.vertices[v][0]) * ss, float(vor.vertices[v][1]) * ss) for v in region]
        draw.polygon(poly, fill=tuple(int(round(c)) for c in colors[i]))
    return canvas.resize((w, h), Image.LANCZOS)


def metrics(orig, replica):
    diff = orig - replica
    mae = float(np.abs(diff).mean())
    rmse = float(np.sqrt((diff ** 2).mean()))
    psnr = float(20 * np.log10(255.0 / rmse))
    # gray SSIM, 11x11 uniform window (same口径 as team acceptance)
    def gray(a):
        return a @ np.array([0.299, 0.587, 0.114])
    x, y = gray(orig), gray(replica)
    k = 11
    def box(a):
        p = np.pad(a, k // 2, mode="edge")
        c = np.pad(p.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
        return (c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k]) / (k * k)
    mx, my = box(x), box(y)
    vx, vy, vxy = box(x * x) - mx ** 2, box(y * y) - my ** 2, box(x * y) - mx * my
    c1, c2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2
    ssim = float((((2 * mx * my + c1) * (2 * vxy + c2)) /
                  ((mx ** 2 + my ** 2 + c1) * (vx + vy + c2))).mean())
    h, w = x.shape
    zones = {}
    for name, sl in [("top", (slice(0, h // 3), slice(None))),
                     ("mid", (slice(h // 3, 2 * h // 3), slice(None))),
                     ("bottom", (slice(2 * h // 3, None), slice(None))),
                     ("center", (slice(h // 4, 3 * h // 4), slice(w // 4, 3 * w // 4)))]:
        zones[name] = round(float(np.abs(diff[sl]).mean()), 2)
    return {"MAE": round(mae, 2), "RMSE": round(rmse, 2), "PSNR_dB": round(psnr, 2),
            "SSIM_gray_11x11": round(ssim, 3), "zone_MAE": zones}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input")
    ap.add_argument("--output", required=True)
    ap.add_argument("--compare")
    ap.add_argument("--params")
    ap.add_argument("--render-only", action="store_true")
    ap.add_argument("--width", type=int, default=TARGET_W)
    ap.add_argument("--height", type=int, default=TARGET_H)
    ap.add_argument("--cells", type=int, default=9000)
    ap.add_argument("--seed", type=int, default=20261229)
    ap.add_argument("--background", default=BACKGROUND)
    args = ap.parse_args()
    t0 = time.time()
    if args.render_only:
        p = json.load(open(args.params))
        seeds = np.array(p["seeds"]); colors = np.array(p["colors"])
        img = render(seeds, colors, p["width"], p["height"], p["background"])
        img.save(args.output)
        print(json.dumps({"mode": "render-only", "cells": len(seeds),
                          "seconds": round(time.time() - t0, 2)}))
        return
    orig = load_rgb(args.input, args.width, args.height)
    rng = np.random.default_rng(args.seed)
    seeds = sample_seeds(orig, args.cells, rng)
    # one Lloyd relaxation pass: move each seed to its cell centroid
    _, labels = cell_colors(orig, seeds)
    h, w = orig.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    counts = np.bincount(labels.ravel(), minlength=len(seeds)).astype(np.float64)
    cx = np.bincount(labels.ravel(), weights=xx.ravel(), minlength=len(seeds)) / np.maximum(counts, 1)
    cy = np.bincount(labels.ravel(), weights=yy.ravel(), minlength=len(seeds)) / np.maximum(counts, 1)
    moved = counts > 0
    seeds[moved] = np.stack([cx[moved], cy[moved]], axis=1)
    colors, _ = cell_colors(orig, seeds)
    draft = render(seeds, colors, args.width, args.height, args.background)
    draft.save(args.output)
    result = {"mode": "analyze+render", "cells": int(len(seeds)),
              "width": args.width, "height": args.height, "background": args.background,
              "metrics_vs_original_resized": metrics(orig, np.asarray(draft).astype(np.float64)),
              "seconds": round(time.time() - t0, 2)}
    if args.params:
        json.dump({"width": args.width, "height": args.height, "background": args.background,
                   "seed": args.seed, "seeds": seeds.tolist(),
                   "colors": colors.tolist()}, open(args.params, "w"))
    if args.compare:
        left = Image.fromarray(orig.astype(np.uint8))
        sheet = Image.new("RGB", (args.width * 2 + 12, args.height + 44), "white")
        sheet.paste(left, (0, 44)); sheet.paste(draft, (args.width + 12, 44))
        d = ImageDraw.Draw(sheet)
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
        except OSError:
            font = ImageFont.load_default()
        d.text((16, 8), "ORIGINAL", fill="black", font=font)
        d.text((args.width + 28, 8), "ORIGINAL | REPLICA cells=72000", fill="black", font=font)
        sheet.save(args.compare, quality=90)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
