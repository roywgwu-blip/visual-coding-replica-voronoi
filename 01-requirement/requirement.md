# Original Requirement — Visual Coding Reference Replication (Illustration, Medium)
Given a reference image, reproduce it with runnable code — not by embedding
the bitmap, not with an AI image generator. General tool: any image in,
code-rendered replica + side-by-side comparison + pixel metrics out.
Scope: 15 references (photos, anime, woodblock, five Van Gogh), all
PD/CC0/CC BY 3.0, licence covering training/evaluation/derivatives.
One method for all: adaptive Voronoi colour blocks, density `--cells`
fillable (default 72000), same command/parameters, width 1024, height
auto by aspect. No bitmap embedded, no base64; params alone rebuild.
Evolution: self-drawn flat reference rejected; real photos required;
density raised measuring directly from originals; final form general
tool + 15 evidence cases + blind test on an unseen image.
