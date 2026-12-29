# Visual Coding Reference Replication — Pure-Code Adaptive Voronoi Colour Blocks

Copyright (c) Fuzhou Yingzhi Technology Co., Ltd. (福州影智科技有限公司).
Produced by our company. 版权归福州影智科技有限公司所有，由本公司制作。

## Every replica image here is drawn by pure code

No AI image model. No diffusion, no GAN, no neural network, no API call,
no agent, no login, and no pasted or embedded bitmap of the original.

Each replica is rebuilt from scratch by ordinary Python code: the program
measures the original image, places tens of thousands of seed points where
the picture has edges and detail, relaxes them once, takes the mean colour
of each Voronoi cell, and draws every cell as a flat-coloured polygon.
What you see in `03-reference/replicas/` is polygons drawn by code —
nothing else. Delete the original and the replica can still be re-rendered
from `params.json` alone (seed points + colours, no bitmap inside).

That is the point of this item: any image in, one command out, and the
result is a picture made entirely by code, reproducible byte for byte
with the same seed.

## What is in this repository

One complete item: requirement, input materials (15 licensed reference
images), reference solution (general tool + 15 replicas/comparisons),
and acceptance rubric. Input-image licences cover AI model training,
evaluation and derivative rewriting (see `02-input/LICENSE-NOTES.md`).

- `01-requirement/` original requirement incl. multi-round evolution
- `02-input/` 15 originals + licence notes (PD/CC0/CC BY 3.0)
- `03-reference/` tool code, README, 15 replicas, 15 comparisons, metrics
- `04-rubric/` visual / functional / quantitative acceptance rubric

## The 15 examples

Real photographs, anime frames, a Japanese woodblock print and five
Van Gogh paintings — deliberately unlike each other, all run through the
same code with the same parameters (`--cells 72000 --width 1024
--seed 20261229`). No per-image tuning, no 15 different methods.
Side-by-side comparisons are in `03-reference/comparisons/`, titled
`ORIGINAL | REPLICA cells=72000`.

## Run it yourself

```bash
cd 03-reference
pip install -r requirements.txt
python3 replicate.py --input <any-image> --out-dir out
```

`--cells` defaults to 72000 and accepts any number: fewer cells for a
bolder mosaic, more cells for a finer one. Every density is measured and
drawn directly from the original image, never stacked on top of a
previous replica.
