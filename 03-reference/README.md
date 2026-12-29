# General Image Replica Tool — Pure Code, Adaptive Voronoi Colour Blocks

Copyright (c) Fuzhou Yingzhi Technology Co., Ltd. (福州影智科技有限公司).
Produced by our company. 版权归福州影智科技有限公司所有，由本公司制作。

## The replica is drawn by pure code

Every replica image produced by this tool is drawn by pure code.
No AI image model, no diffusion, no GAN, no neural network, no API,
no agent and no login is involved, and the original bitmap is never
pasted, traced or embedded into the output.

How it works, step by step:

1. Measure the original: edge strength and local variance say where the
   picture carries detail and where it is flat.
2. Scatter seed points with density following that measurement — many
   seeds on faces, edges and texture, few on sky and flat colour.
3. Run one Lloyd relaxation so the seeds settle evenly inside their
   regions.
4. Build the Voronoi cells and take each cell's mean colour from the
   original.
5. Draw every cell as a flat-coloured polygon with Pillow. That drawing
   — tens of thousands of polygons — is the replica.

Because the replica is only seed points plus colours, `params.json`
contains no bitmap at all, and `--render-only` rebuilds the identical
image from those parameters alone, without ever reading the original.
Same seed, same output, byte for byte.

## Usage

Any image in, one command out: replica + comparison + metrics + params.

Dependencies: Python 3.10+ (tested 3.12.3), numpy 1.26.4, Pillow 10.2.0,
scipy 1.11.4.

```bash
pip install -r requirements.txt
python3 replicate.py --input <any-image> --out-dir <dir>
```

Optional: `--cells 72000` (any number — this is the density dial: fewer
cells, bolder mosaic; more cells, finer detail), `--width 1024`,
`--seed 20261229`. Each density is measured and drawn directly from the
original image, never stacked on a previous replica.

Outputs: `replica.png`, `compare.jpg` (titled `ORIGINAL | REPLICA
cells=<n>`), `metrics.json`, `params.json`.

## The 15 examples in this folder

`replicas/` and `comparisons/` hold 15 results — photographs, anime,
Hokusai and five Van Goghs — all produced by this same code with uniform
parameters: cells 72000, width 1024, seed 20261229. No per-image tuning.
`blind-test-replica.png` is an extra image the tool had never seen,
run with the same command and defaults.
