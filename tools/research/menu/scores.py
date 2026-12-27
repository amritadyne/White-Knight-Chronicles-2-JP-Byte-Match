import sys; sys.path.insert(0,'tools/research/menu'); import vary,os
from concurrent.futures import ThreadPoolExecutor
def f(p): return vary.score(open(p).read())[0],os.path.basename(p)[:-4]
with ThreadPoolExecutor(4) as ex:
    for z,a in sorted(ex.map(f,sys.argv[1:])): print(a,z)
