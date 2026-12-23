# ns.py NEAR,NEAR ADDR...: show near states
import sys,pickle; sys.path.insert(0,'tools'); from beam import *; import beam
from pathlib import Path
P._worker_init(); beam._W.update(P._W); C={}
for f in sys.argv[1].split(','):
    for a,x in pickle.load(open(f,'rb')).items():
        if a not in C or x[0]<C[a][0]: C[a]=x
for A in sys.argv[2:]:
    a=int(A,16); s,v=C[a]; v=v if len(v)>3 else ('',*v)
    pickle.dump({a:(s,v)},open('build/beam/m/one.near','wb')); beam.show(Path('build/beam/m/one.txt'),[A])
