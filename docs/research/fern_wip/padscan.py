import os,re,sys,glob,collections,sweep
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; sweep.flags(['-O3'])
m=set(open(S+'/m_now.txt').read().split())|{f[:8] for f in os.listdir(S+'/hkok')}
D=collections.defaultdict(list)
for f in glob.glob('build/try/sw/*.cpp'):
    a=os.path.basename(f)[:8]
    if re.fullmatch('[0-9a-f]{8}',a) and a not in m and 0xae88ac<=int(a,16)<0xc80000 and int(a,16)%16: D[a].append(f)
print(len(D),sum(map(len,D.values())),flush=True)
def scan(a):
    out=[];seen=set()
    for f in D[a]:
        s=open(f).read().replace(sweep.EX,'',1)
        if s in seen or '\\tnop' in s: continue
        seen.add(s)
        n=len(seen)
        r=sweep.one((a,'pad',f,s))
        if r[0]<1: 
            p=int(a,16)%16//4
            s2='// the function starts at %d mod 16 in the original file\n__asm__(".text\\n'%(p*4)+'\\tnop\\n'*p+'");\n'+s
            q=sweep.one((a,'pad',f,s2))
            out.append((r[0],q[0],f))
            if q[0]==0: sweep.keep(q[2],a); print(a,'KEPT',f,flush=True); return
    if out: print(a,min(out),flush=True)
with ThreadPoolExecutor(4) as p: list(p.map(scan,D))
