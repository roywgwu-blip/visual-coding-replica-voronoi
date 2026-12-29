# Acceptance Rubric
Visual: V1 subject/position match; V2 colours/light-dark match, background
recognisable; V3 aspect preserved, comparison title ORIGINAL | REPLICA
cells=72000; V4 texture smoothing disclosed.
Functional: F1 clean env one command produces replica/comparison/metrics/
params, no login/API/model; F2 --cells any number, default 72000;
F3 same command/parameters all 15, no per-image tuning; F4 no bitmap/
base64 embedded, params rebuild replica; F5 blind unseen image runs.
Quantitative: Q1 MAE/RMSE/PSNR/SSIM reported all 15 (MAE 1.65-12.41,
SSIM 0.572-0.961); Q2 independent recomputation 13/15 exact, 2 within
JPEG noise; Q3 blind MAE 8.29 SSIM 0.506; Q4 runtime ~8-14s/image.
