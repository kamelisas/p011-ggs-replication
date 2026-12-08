# P011 – GGS vs MI-FGSM (replication)

Replication of **"Enhancing Adversarial Transferability by Balancing Exploration and Exploitation with Gradient-Guided Sampling"** (Niu et al., ICCV 2025, [arXiv:2511.00411](https://arxiv.org/abs/2511.00411)).
Course project, _AI and Cybersecurity_, University of Luxembourg. Author: Kamelisa Selami.

## How to run

1. Open `P011_GGS_vs_MIFGSM.ipynb` in **Google Colab**.
2. **Runtime → Change runtime type → T4 GPU**.
3. **Runtime → Run all** (about 75 minutes). Results are downloaded as `results.zip` at the end.

The notebook clones the authors' code ([github.com/anuin-cat/GGS](https://github.com/anuin-cat/GGS), commit `5872a24`) and downloads the pretrained models automatically.

## What is in this repository

| File                       | Content                                               |
| -------------------------- | ----------------------------------------------------- |
| `P011_GGS_vs_MIFGSM.ipynb` | The full experiment, with all outputs                 |
| `run_seeded.py`            | Runs the authors' `main.py` with a chosen random seed |
| `eval_9models.py`          | Evaluates on all 9 models of the paper's Table 1      |
| `plot_slides.py`           | Re-draws the presentation charts from the CSV files   |
| `results/`                 | All result tables (CSV) and charts (PNG)              |
| `docs/cell_by_cell.md`     | Short explanation of each notebook cell               |

## Experiment

- **Goal:** does GGS transfer better than MI-FGSM with the same budget, and do my numbers match the paper?
- **Data:** first 200 of the paper's 1000 ImageNet-compatible images (the course asked for 100–200).
- **Surrogate:** ResNet-50. **Targets:** the 9 models of the paper's Table 1 (6 normal, 3 adversarially trained).
- **Budget:** ε = 16/255, 10 steps of 1.6/255. GGS: 20 neighbours, ζ = 2ε. MI-FGSM = the same code with `--num_neighbor 1 --zeta 0`.
- **Metric:** attack success rate (ASR) = % of attacked images the model gets wrong.

## Main result (average over 9 models)

|                                                | MI-FGSM   | GGS       |
| ---------------------------------------------- | --------- | --------- |
| Paper (1000 images)                            | 36.5%     | 82.1%     |
| **My run (200 images, GGS = mean of 3 seeds)** | **34.4%** | **82.6%** |

Per-model numbers: `results/paper_vs_mine_9models.csv`.

## Additional experiments

| Experiment                                              | Result                                     |
| ------------------------------------------------------- | ------------------------------------------ |
| Ablation on N (1, 5, 10, 20)                            | 45% → 70% → 79% → 83%; time grows linearly |
| Run time (Colab T4, 200 images)                         | MI-FGSM 26 s, GGS about 290 s (about 11x)  |
| 3 seeds                                                 | GGS varies by only ±0.5–2.8 points         |
| Conditional ASR (only images correct before the attack) | MI-FGSM 41.1 → 36.0, GGS 85.0 → 84.0       |
| JPEG compression, quality 75 (6 models)                 | Almost no effect: GGS 85.4 → 84.3          |

## Limits

- 200 images instead of 1000; newer pretrained weights than the paper.
- JPEG was tested on the 6 normal models only; other defences, targeted attacks and the physical world were not tested.

## Credit

The attack and evaluation code is the authors' ([anuin-cat/GGS](https://github.com/anuin-cat/GGS)); it is cloned by the notebook, not copied here. The weights of the 3 adversarially trained models come from [ylhz/tf_to_pytorch_model](https://github.com/ylhz/tf_to_pytorch_model).
