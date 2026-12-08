# Same file as the one written by notebook cell 14b (kept here so the code is visible in the repo).
# Loads the authors' main.py and switches on the evaluation line they left commented out
# (adds the 3 adversarially trained models, ens_model_paper). Nothing else changes.
# Needs the converted weights at models/npy/ (see notebook cell 14a).
import sys
sys.argv = ['main.py'] + sys.argv[1:]
src = open('main.py').read()
old = 'load_pretrained_model(cnn_model_paper, inv_model_paper, vit_model_paper):'
assert old in src, 'main.py changed: evaluation line not found'
src = src.replace(old, 'load_pretrained_model(cnn_model_paper, inv_model_paper, vit_model_paper, ens_model_paper):', 1)
exec(compile(src, 'main.py', 'exec'), {'__name__': '__main__', '__file__': 'main.py'})
