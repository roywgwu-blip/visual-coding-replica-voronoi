# General Image Replica Tool (adaptive Voronoi colour blocks)
Copyright (c) Fuzhou Yingzhi Technology Co., Ltd. (福州影智科技有限公司).
Any image in, one command out: replica + comparison + metrics + params.
No agent/model/API/login dependency; fixed seed, reproducible.
Dependencies: Python 3.10+ (tested 3.12.3), numpy 1.26.4, Pillow 10.2.0,
scipy 1.11.4. Install: `pip install -r requirements.txt`
Usage: `python3 replicate.py --input <any-image> --out-dir <dir>`
optional `--cells 72000` (any number), `--width 1024`, `--seed 20261229`.
Outputs replica.png, compare.jpg (ORIGINAL | REPLICA cells=<n>),
metrics.json, params.json (seeds+colours, no bitmap; `--render-only`
in the engine rebuilds from params alone).
Uniform parameters for all 15: cells 72000, width 1024, seed 20261229.
Method: seed density from edge strength + local variance, one Lloyd
relaxation, cell mean colours, polygon rendering in code.
