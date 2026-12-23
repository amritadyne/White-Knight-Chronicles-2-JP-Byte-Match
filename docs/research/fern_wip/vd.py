# vd.py VERSION ADDR...: source and diff of one raw lift version
import sys,pickle; sys.path.insert(0,'tools'); from beam import *; import beam
from pathlib import Path
P._worker_init(); beam._W.update(P._W)
for A in sys.argv[2:]:
    a=int(A,16)
    for v in beam._lifted(a)[1]:
        if v[0]==sys.argv[1]:
            pickle.dump({a:(1,('x',*v[1:4]))},open('build/beam/m/one.near','wb')); Path('build/beam/m/one.txt').touch(); beam.show(Path('build/beam/m/one.txt'),['%08x'%a]); break
