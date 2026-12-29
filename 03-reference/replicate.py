#!/usr/bin/env python3
"""Generic entry point for the final  replica engine.

Final method.
command + same default parameters for all 15 images, no per-image tuning.
This wrapper only adds: any input image, aspect-preserved sizing, and a
uniform output set (replica.png + compare.jpg + metrics.json + params.json).
The engine itself is voronoi_engine.py, unchanged.

Usage:
    python3 replicate.py --input <any-image> --out-dir <dir>
                         [--cells 72000] [--width 1024] [--seed 20261229]
    --cells is a fillable variable: any number, e.g. 18000 / 72345 / 72000.

Dependencies: Python 3.10+, numpy, Pillow, scipy (see requirements.txt).
No model/API/login/private skill. Direct measurement of the input only;
no bitmap embedded (params.json = seeds + cell colours, --render-only in
the engine rebuilds the replica from parameters alone).
"""
import argparse, json, os, time
import numpy as np
from PIL import Image, ImageDraw

import voronoi_engine as engine

DEFAULT_CELLS = 72000
DEFAULT_SEED = 20261229
BACKGROUND = engine.BACKGROUND


def main():
    ap = argparse.ArgumentParser(description="Replicate any image (Voronoi colour-block engine).")
    ap.add_argument("--input", required=True, help="any input image path")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--cells", type=int, default=DEFAULT_CELLS,
                    help="fillable variable, any number; default 72000 (boss-locked)")
    ap.add_argument("--width", type=int, default=1024, help="output width, aspect preserved")
    ap.add_argument("--seed", type=int, default=DEFAULT_SEED)
    args = ap.parse_args()
    t0 = time.time()
    src = Image.open(args.input).convert("RGB")
    h = max(1, round(src.height * args.width / src.width))
    w = args.width
    orig = engine.load_rgb(args.input, w, h)
    rng = np.random.default_rng(args.seed)
    seeds = engine.sample_seeds(orig, args.cells, rng)
    # one Lloyd relaxation pass (same as engine main)
    _, labels = engine.cell_colors(orig, seeds)
    yy, xx = np.mgrid[0:h, 0:w]
    counts = np.bincount(labels.ravel(), minlength=len(seeds)).astype(np.float64)
    cx = np.bincount(labels.ravel(), weights=xx.ravel(), minlength=len(seeds)) / np.maximum(counts, 1)
    cy = np.bincount(labels.ravel(), weights=yy.ravel(), minlength=len(seeds)) / np.maximum(counts, 1)
    moved = counts > 0
    seeds[moved] = np.stack([cx[moved], cy[moved]], axis=1)
    colors, _ = engine.cell_colors(orig, seeds)
    replica = engine.render(seeds, colors, w, h, BACKGROUND)
    os.makedirs(args.out_dir, exist_ok=True)
    replica.save(os.path.join(args.out_dir, "replica.png"))
    left = Image.fromarray(orig.astype(np.uint8))
    scale = 512 / w
    pair = [im.resize((512, max(1, round(h * scale))), Image.LANCZOS) for im in (left, replica)]
    comp = Image.new("RGB", (1024, pair[0].height + 28), (255, 255, 255))
    dr = ImageDraw.Draw(comp)
    dr.text((6, 8), "ORIGINAL", fill=(0, 0, 0))
    dr.text((518, 8), f"REPLICA cells={args.cells}", fill=(0, 0, 0))
    comp.paste(pair[0], (0, 28)); comp.paste(pair[1], (512, 28))
    comp.save(os.path.join(args.out_dir, "compare.jpg"), quality=88)
    with open(os.path.join(args.out_dir, "params.json"), "w") as f:
        json.dump({"width": w, "height": h, "background": BACKGROUND,
                   "seed": args.seed, "seeds": seeds.tolist(),
                   "colors": colors.tolist()}, f)
    info = {"input": os.path.basename(args.input), "size": [w, h],
            "cells_requested": args.cells, "cells_total_with_frame": int(len(seeds)),
            "seed": args.seed, "background": BACKGROUND,
            "engine": "voronoi_engine.py (adaptive Voronoi, direct measurement, no bitmap embedded)",
            "metrics_vs_input_resized": engine.metrics(orig, np.asarray(replica).astype(np.float64)),
            "seconds": round(time.time() - t0, 2)}
    with open(os.path.join(args.out_dir, "metrics.json"), "w") as f:
        json.dump(info, f, ensure_ascii=False, indent=2)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
