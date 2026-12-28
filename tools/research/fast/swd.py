# swd.py: sweep(addr, variants {name:src}, anchor, ns) declarations inserted before anchor; one TU each
import bat,sys,os
from concurrent.futures import ThreadPoolExecutor
import re,subprocess
S=os.environ['S']
ERR=[]
B_='tools/ppu-gcc/'
def compf(a,k,s,fl):
    b=S+'/tdir/w%d_%d'%(os.getpid(),k); open(b+'.cpp','w').write(s)
    r=subprocess.run([B_+'bin/ppu-lv2-g++','-B'+B_+'libexec/gcc/ppu-lv2/4.1.1/','-B'+B_+'bin/ppu-lv2-','-Iinclude']+fl+['-c','-o',b+'.o',b+'.cpp'],capture_output=True,text=True)
    if r.returncode: ERR.append(r.stderr[:400]); return 'x'
    d=bat.dump(b+'.o'); os.remove(b+'.o'); os.remove(b+'.cpp')
    m=re.search(r'<(\.\w*%s\w*)>:\n(.*?)(?=\n\n|\Z)'%a,d,re.S); o=bat.norm(bat.parse(m[2]))
    while o and o[-1] in('nop',): o.pop()
    return m[1],o
def sweep(a,V,anchor,ns,save=None,top=3,fl=['-O2']):
    T=bat.target(a); out=[]
    J=[(k,n) for k in V for n in ns]
    def g(c):
        i,(k,n)=c; s=V[k]; assert anchor in s
        s=s.replace(anchor,''.join('extern int zz%d;'%z for z in range(n))+'\n'+anchor,1); r=compf(a,i,s,fl)
        v=bat.sc(T,r[1]) if not isinstance(r,str) else 9999
        if v==0 and save and not os.path.exists(save): open(save,'w').write(s)
        return v,k,n
    with ThreadPoolExecutor(4) as ex: R=list(ex.map(g,enumerate(J)))
    for k in V:
        r=sorted((v,n) for v,kk,n in R if kk==k); print(k,r[:top],flush=True)
    return R
