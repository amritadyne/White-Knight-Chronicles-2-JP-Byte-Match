from alt import *
import bat
exec(open(S+'/u2/yo3.py').read().split('import itertools')[1].split("run(")[0].replace('from alt import *',''))
r,D=bat.score('00b02e4c',V,fl=['-O2'])
for k in (10,15,20): print(k); bat.show('00b02e4c',D[k],900)
