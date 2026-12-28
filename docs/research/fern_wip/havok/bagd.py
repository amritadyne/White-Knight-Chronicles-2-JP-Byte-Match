"""bagd.py ADDR FILE: instruction bag difference (registers blanked) and our listing"""
from hv1 import *; from collections import Counter
a=sys.argv[1]; s=open(sys.argv[2]).read(); s=s if 'wkc2.h' in s else '#include "wkc2.h"\n'+s; init(a,s); O=O_(s)
c=Counter(gmk.nz(gmk.TG)); d=Counter(gmk.nz(O)); print('missing',dict(c-d)); print('extra',dict(d-c)); print(';'.join(O).replace('clrldi','zx'))
