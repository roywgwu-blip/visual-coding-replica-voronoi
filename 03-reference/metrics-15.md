# 15-image metrics (same command, --cells 72000 --width 1024 --seed 20261229)

Adaptive Voronoi colour blocks, direct measurement, no bitmap embedded. Metrics vs source resized (Lanczos) to 1024xH. Independent recomputation matched 13/15 exactly; 08/09 within JPEG noise.

| # | image | author | licence | size | MAE | RMSE | PSNR | SSIM | seconds |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Mount Hood reflected in Mirror Lake, Oregon | Oregon's Mt. Hood Territory | Public domain | 1024×813 | 5.54 | 11.61 | 26.84 | 0.836 | 7.81 |
| 2 | M (Unsplash) | Marivi Pazos | CC0 | 1024×683 | 3.96 | 8.37 | 29.67 | 0.906 | 8.02 |
| 3 | Vulpes vulpes ssp fulvus | Joanne Redwood | CC0 | 1024×768 | 3.66 | 7.27 | 30.9 | 0.91 | 7.76 |
| 4 | Dry Desolation | Andrzej Kryszpiniuk | CC0 | 1024×683 | 2.3 | 5.25 | 33.73 | 0.909 | 7.81 |
| 5 | Castlepoint lighthouse | Pseudopanax | Public domain | 1024×678 | 7.61 | 13.77 | 25.35 | 0.78 | 8.19 |
| 6 | Bearded man in hoodie | Ryan Holloway | CC0 | 1024×683 | 1.65 | 3.49 | 37.27 | 0.961 | 7.91 |
| 7 | Cat eyes up close | Lucia Velez | CC0 | 1024×683 | 6.7 | 11.4 | 26.99 | 0.83 | 7.68 |
| 8 | Sara Anime Portrait  LPCpreviewsara | ZaPaper / RPG Action (OpenGameArt) | CC BY 3.0 须署名 | 1024×1382 | 4.19 | 9.68 | 28.41 | 0.934 | 8.59 |
| 9 | Anime school background | Homunculus (OpenGameArt) | CC BY 3.0 须署名 | 1024×768 | 6.86 | 17.13 | 23.46 | 0.874 | 7.59 |
| 10 | 神奈川冲浪里 | 葛饰北斋 | Public domain | 1024×688 | 10.7 | 21.0 | 21.69 | 0.755 | 7.94 |
| 11 | The Starry Night | Vincent van Gogh | Public domain | 1024×811 | 12.41 | 17.27 | 23.38 | 0.613 | 8.08 |
| 12 | Sunflowers F458 | Vincent van Gogh | Public domain | 1024×1342 | 7.72 | 11.7 | 26.77 | 0.606 | 9.23 |
| 13 | Wheat Field with Cypresses (National Gallery) | Vincent van Gogh | Public domain | 1024×814 | 8.18 | 12.91 | 25.92 | 0.707 | 8.14 |
| 14 | Self-Portrait 1889 | Vincent van Gogh | Public domain | 1024×1245 | 8.0 | 11.12 | 27.21 | 0.643 | 8.96 |
| 15 | Starry Night on the Rhone | Vincent van Gogh | Public domain | 1024×791 | 9.55 | 15.16 | 24.52 | 0.572 | 8.16 |

Range: MAE 1.65-12.41, SSIM 0.572-0.961.
