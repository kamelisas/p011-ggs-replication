# Notebook, cell by cell (study notes)

1. **Setup:** goes to `/content` (so re-running doesn't nest folders), clones the authors' repo, pins it to `COMMIT`, prints the commit, installs `timm` and `prettytable`.
2. **Environment:** prints Python, torch, torchvision, timm versions and the GPU.
   - **2b.** prints the authors' default arguments, to check them against the paper's settings.
3. **Settings + subset:** first 200 rows of `data/images.csv` copied to `data_sub/`; clean copies in `results_clean/` for the baseline row.
4. **Seeded wrapper (`run_seeded.py`):** the authors' `main()` always calls `set_seed()` with seed 17. The wrapper replaces only that call with `set_seed(<my seed>)` and runs `main.py` otherwise unchanged.
5. **Helpers:** `attack()` runs and times one attack; `evaluate()` runs `main.py --eval` and parses the ASR table.
6. **Attacks:** MI-FGSM once (deterministic), GGS with seeds 0, 1, 2.
7. **Evaluation:** ASR per model for clean, MI-FGSM, GGS; GGS mean and std over seeds; gain column.
8. **Chart:** bars per model, error bars = std over seeds.
9. **Conditional ASR:** (ASR − clean error) / (100 − clean error). Removes images that were already wrong.
10. **Ablation:** GGS with N = 1, 5, 10 (N = 20 reused from cell 6); average ASR on the 5 unseen models and time.
11. **Cost:** run times and the GGS / MI-FGSM time ratio; chart ASR and time vs N.
12. **Visual demo:** DenseNet-121 predictions on clean / MI-FGSM / GGS images; prints a sanity check comparing the demo's ASR with the official evaluation.
12b. **JPEG defence:** compresses clean, MI-FGSM and GGS images with JPEG quality 75 and re-evaluates them.
14. **Defended models:** (a) downloads the converted weights of the 3 adversarially trained models to `models/npy/`; (b) writes `eval_9models.py`, which switches on the authors' commented-out evaluation line; (c) re-evaluates the existing images on all 9 models and compares with the paper's full Table 1.
13. **Download:** zips `/content/results`.

## Questions you should be able to answer
- Why does `--num_neighbor 1 --zeta 0` equal MI-FGSM?
- Why run GGS with 3 seeds but MI-FGSM only once?
- Why is the ResNet-50 column not a transfer result?
- What is the difference between ASR and conditional ASR, and what assumption does cell 9 make?
- What does the ablation show about exploration, and what does it cost?
- Why can absolute numbers differ from the paper?

## What the authors' attack code does (attack/ggs.py), checked
- `zeta` is multiplied by epsilon inside the attack: zeta = 2 means 2 x eps, as in the paper.
- Momentum decay = 1.0 and step alpha = 1.6/255 are the attack's own defaults. `main.py` does NOT pass `--momentum` or `--alpha` to the attack, so those two command-line flags have no effect.
- Inner loop over N neighbours: neighbour 1 is a purely random point in [-zeta, zeta]; neighbours 2..N use |random| x sign(gradient of the PREVIOUS NEIGHBOUR). The N gradients are averaged.
- Momentum: m = m + g / mean(|g|); update: delta = clip(delta + alpha * sign(m), -eps, eps), then clipped to valid pixels.
- With N = 1 and zeta = 0: one sample, no noise, i.e. exactly MI-FGSM.
- With N = 1 and zeta = 2 eps (ablation point): one RANDOM sample, not a guided one.
- Randomness comes from `uniform_()`, so the seed changes the result; `main.py` fixes seed 17 and deterministic cuDNN.
- ASR in `main.py`: (1 - correct/total) x 100 over all images.
