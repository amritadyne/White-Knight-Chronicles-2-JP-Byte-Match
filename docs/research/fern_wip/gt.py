# gt.V(addr,[whole files defining fn_ADDR]) scores each (separate compile), prints the best diff, stores 0 in gm/; gt.X(src,[(old,[new..])]) product
import os,re,subprocess,difflib,itertools
from concurrent.futures import ThreadPoolExecutor
import bat
from g1 import tr
S=os.environ['S']; FL=os.environ['FL'].split(); B=bat.B; _n=itertools.count()
def one(a,t):
    b='build/try/gt_%d_%s_%d'%(os.getpid(),a,next(_n)); open(b+'.cpp','w').write(t+'\n')
    r=subprocess.run([B+'bin/ppu-lv2-g++','-B'+B+'libexec/gcc/ppu-lv2/4.1.1/','-B'+B+'bin/ppu-lv2-','-Iinclude']+FL+['-c','-o',b+'.o',b+'.cpp'],capture_output=True,text=True)
    os.unlink(b+'.cpp')
    if r.returncode: return None,r.stderr[:500]
    L=[];on=0
    for l in bat.dump(b+'.o').splitlines():
        m=re.match(r'[0-9a-f]+ <(.*)>:$',l)
        if m: on=m[1]=='.fn_'+a; continue
        if on: L.append(l)
    os.unlink(b+'.o'); return bat.norm(bat.parse('\n'.join(L))),''
def X(s,E):
    O=[]
    for o,n in E:
        if o not in s: print('NOT FOUND',o[:60])
    for c in itertools.product(*[[(o,x) for x in [o]+n] for o,n in E]):
        t=s
        for o,x in c: t=t.replace(o,x)
        O.append(t)
    return O
def V(a,srcs,show=900,save=True):
    T=bat.target(a)
    with ThreadPoolExecutor(4) as p: R=list(p.map(lambda t:one(a,t),srcs))
    sc=[bat.sc(T,r[0]) if r[0] else 999 for r in R]; k=min(range(len(sc)),key=sc.__getitem__)
    print(a,sc[:60],'best',k,sc[k],flush=True)
    if sc[k]==999: print(R[k][1]); return
    if save: open(S+'/gm/best_%s.txt'%a,'w').write(srcs[k])
    if sc[k]==0: tr(a,srcs[k])
    elif show: print(';'.join(list(difflib.unified_diff(T,R[k][0],n=1,lineterm=''))[2:])[:show])
