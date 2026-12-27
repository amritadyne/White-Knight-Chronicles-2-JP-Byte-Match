# dlv.py: try variants of one function inside the whole file: go(addr, marker text to replace, [replacements])
import os,subprocess,re,bat
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; B=bat.B
def comp1(t):
    i,z=t; b='build/try/dlv_%d_%d'%(os.getpid(),i); open(b+'.c','w').write(z)
    r=subprocess.run([B+'bin/ppu-lv2-gcc','-Iinclude','-O2','-c','-o',b+'.o',b+'.c'],capture_output=True,text=True); os.unlink(b+'.c')
    if r.returncode: (i<3) and print(i,[l for l in r.stderr.split('\n') if 'error' in l][:2]); return i,{}
    F={};cur=None
    for l in bat.dump(b+'.o').splitlines():
        m=re.match(r'[0-9a-f]+ <(.*)>:$',l)
        if m: cur=m[1]; F[cur]=[]; continue
        if cur: F[cur].append(l)
    os.unlink(b+'.o'); return i,F
def go(a,srcs,w=600,show=1):
    T=bat.target(a)
    with ThreadPoolExecutor(4) as p: R=dict(p.map(comp1,enumerate(srcs)))
    r=[]
    for i in range(len(srcs)):
        x=R[i].get('.fn_'+a); r.append((bat.sc(T,bat.norm(bat.parse('\n'.join(x)))) if x else 999,i))
    r.sort(); print(a,r[:12])
    i=r[0][1]
    if show and r[0][0]<999: bat.show(a,bat.norm(bat.parse('\n'.join(R[i]['.fn_'+a]))),w)
    return r
def fun(z,name):
    m=[x for x in re.finditer(r'(?m)^.*\b%s\([^;\n]*\) \{.*$'%name,z)][-1]; return m.group(0)
