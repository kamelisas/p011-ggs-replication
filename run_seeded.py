# SEED WRAPPER (my code; same file as notebook cell 4) – run the authors' main.py with a seed we choose.
# Their main() always calls set_seed() with seed 17. We read main.py, change only that call
# to set_seed(<our seed>), and run it. Everything else in their code stays the same.
# Usage (inside the authors' GGS folder): python run_seeded.py <seed> --model resnet50 ...
import sys
seed = int(sys.argv[1])                                # first argument = the seed
sys.argv = ['main.py'] + sys.argv[2:]                  # the other arguments go to main.py unchanged
src = open('main.py').read()
assert '    set_seed()\n' in src, 'main.py changed: set_seed() call not found'   # safety check
src = src.replace('    set_seed()\n', f'    set_seed({seed})\n', 1)             # the only change
exec(compile(src, 'main.py', 'exec'), {'__name__': '__main__', '__file__': 'main.py'})   # run it
