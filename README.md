# Visual Coding Reference Replication — Adaptive Voronoi Colour Blocks

Copyright (c) Fuzhou Yingzhi Technology Co., Ltd. (福州影智科技有限公司).
Produced by our company. 版权归福州影智科技有限公司所有，由本公司制作。

One complete item: requirement, input materials (15 licensed reference
images), reference solution (general tool + 15 replicas/comparisons),
and acceptance rubric. Input-image licences cover AI model training,
evaluation and derivative rewriting (see 02-input/LICENSE-NOTES.md).

- `01-requirement/` original requirement incl. multi-round evolution
- `02-input/` 15 originals + licence notes (PD/CC0/CC BY 3.0)
- `03-reference/` tool code, README, 15 replicas, 15 comparisons, metrics
- `04-rubric/` visual / functional / quantitative acceptance rubric

Run: `cd 03-reference && pip install -r requirements.txt && python3 replicate.py --input <any-image> --out-dir out`
`--cells` defaults to 72000 and accepts any number.
