# cs.score(addr, [C sources], flags): like bat.score, compiled one by one as C
import bat,subprocess,os,re,threading
from concurrent.futures import ThreadPoolExecutor
B=bat.B
def one(t):
    i,s,fl,lang=t; b='build/try/cs_%d_%d'%(os.getpid(),i); open(b+'.'+lang,'w').write(s)
    r=subprocess.run([B+'bin/ppu-lv2-'+('gcc' if lang=='c' else 'g++'),'-B'+B+'libexec/gcc/ppu-lv2/4.1.1/','-B'+B+'bin/ppu-lv2-','-Iinclude']+fl+['-c','-o',b+'.o',b+'.'+lang],capture_output=True,text=True); os.unlink(b+'.'+lang)
    if r.returncode: one.err=r.stderr[:500]; return i,None
    L=[];cur=0
    for l in bat.dump(b+'.o').splitlines():
        m=re.match(r'[0-9a-f]+ <(.*)>:$',l)
        if m: cur=m[1] in('.f','._Z1f') or m[1].startswith('._Z1f') or m[1].startswith('.fn_') and m[1][1:] in s; continue
        if cur: L.append(l)
    os.unlink(b+'.o'); return i,bat.norm(bat.parse('\n'.join(L)))
def score(a,V,fl=['-O2'],lang='c'):
    T=bat.target(a)
    with ThreadPoolExecutor(4) as p: R=dict(p.map(one,[(i,s,fl,lang) for i,s in enumerate(V)]))
    return [bat.sc(T,R[i]) if R[i] else 999 for i in range(len(V))],R
