# fl3.py LO HI: score all best/near files with other flags
import os,sys,glob,bat
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; lo,hi=int(sys.argv[1],16),int(sys.argv[2],16)
have=set(open(S+'/m_now.txt').read().split())|{g[-12:-4] for g in glob.glob(S+'/gm/*.cpp')}
fs={}
for f in glob.glob(S+'/best/*.cpp')+glob.glob(S+'/tym/p*_*.cpp')+glob.glob(S+'/keep/*.cpp'):
    a=f[-12:-4]
    try: x=int(a,16)
    except ValueError: continue
    if lo<=x<hi and a not in have: fs.setdefault(a,[]).append(f)
FLS=[['-O2'],['-O3'],['-O2','-fno-exceptions'],['-O3','-fno-exceptions'],['-O2','-fno-strict-aliasing'],['-O3','-fno-strict-aliasing']]
def one(a):
    L=[open(f).read() for f in fs[a]][:24]; o=[]
    for fl in FLS:
        try: r,D=bat.score(a,L,fl=fl); m=min(r); o.append((m,fs[a][r.index(m)]))
        except Exception as e: o.append((999,''))
    return a,o
for a,o in map(one,sorted(fs)):
    if min(x[0] for x in o[1:])<o[0][0]: print(a,[x[0] for x in o],min(o[1:])[1][len(S)+1:],flush=True)
print('done',len(fs))
