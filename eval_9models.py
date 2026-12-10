# 9-MODEL EVALUATION (my code; same file as notebook cell 14b) – same idea as run_seeded.py.
# The authors' main.py already has a line that adds the 3 defended models, but it is commented out.
# We read main.py, switch that line on, and run it. Nothing else changes.
import sys
sys.argv = ['main.py'] + sys.argv[1:]                  # pass all arguments to main.py unchanged
src = open('main.py').read()
old = 'load_pretrained_model(cnn_model_paper, inv_model_paper, vit_model_paper):'
assert old in src, 'main.py changed: evaluation line not found'   # safety check
src = src.replace(old, 'load_pretrained_model(cnn_model_paper, inv_model_paper, vit_model_paper, ens_model_paper):', 1)
exec(compile(src, 'main.py', 'exec'), {'__name__': '__main__', '__file__': 'main.py'})
