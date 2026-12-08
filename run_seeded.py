# Small wrapper (my code). The authors' main() always calls set_seed() with a fixed seed (17).
# This wrapper replaces that one call with set_seed(<seed>), then runs the authors' main.py otherwise unchanged.
# Usage (inside the authors' GGS folder): python run_seeded.py <seed> --model resnet50 ...
import sys
seed = int(sys.argv[1])
sys.argv = ['main.py'] + sys.argv[2:]                  # pass the remaining arguments to main.py
src = open('main.py').read()
assert '    set_seed()\n' in src, 'main.py changed: set_seed() call not found'
src = src.replace('    set_seed()\n', f'    set_seed({seed})\n', 1)
exec(compile(src, 'main.py', 'exec'), {'__name__': '__main__', '__file__': 'main.py'})
