"""fo.py MAX [ADDR...]: single-bit u32 flags as a flag-word class: struct FW { u32 v; void off(u32 m) { v &= ~m; } void on(..) };
`x->f4` -> `(x->v & 4)`, `= 0` -> off(4), `= 1` -> on(4) or v |= 4. (target: mr r9,rS; lwzu r0,K(r9); rlwinm; stw r0,0(r9))"""
import sys,re,os,itertools; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
FW='struct FW_ { u32 v; void off(u32 m) { v &= ~m; } void on(u32 m) { v |= m; } bool is(u32 m) const { return (v & m) != 0; } };\n'
RUN=re.compile(r'(?:(?:u32|int|bool|unsigned|unsigned int) (?:\w* ?: ?\d+(?:, )?)+; ?)+')
def conv(t,rd,on):
    i0=t.find('#include "wkc2.h"')+len('#include "wkc2.h"'); x=t; n=0; masks={}
    def one(m):
        nonlocal n
        pos=0; L=[]
        for d in re.finditer(r'(\w*) ?: ?(\d+)(?=[,;])',m[0]):
            w=int(d[2]); 
            if w==1 and d[1]: L.append((d[1],1<<(31-pos)))
            pos+=w
        if pos>32 or not L or m[0].count('u64'): return m[0]
        n+=1; f='fw%d_'%n
        for a,b in L: masks[a]=(f,b)
        return 'FW_ %s; '%f
    y=RUN.sub(one,t[i0:])
    if not n: return None
    for a,(f,b) in masks.items():
        B='0x%xu'%b
        E=r'((?:->|\.))%s\b'%a
        y=re.sub(E+r' = (?:0|false);',lambda m:'%s%s.off(%s);'%(m[1],f,B),y)
        y=re.sub(E+r' = (?:1|true);',lambda m:('%s%s.on(%s);' if on else '%s%s.v |= %s;')%(m[1],f,B),y)
        y=re.sub(r'(?<=[{;] )%s = 0;'%a,'%s.off(%s);'%(f,B),y); y=re.sub(r'(?<=[{;] )%s = 1;'%a,'%s.on(%s);'%(f,B),y)
        y=re.sub(r'(?<=return )%s;'%a,'(%s.v & %s) != 0;'%(f,B),y)
        if rd: y=re.sub(E+r'(?! =[^=])',lambda m:'%s%s.is(%s)'%(m[1],f,B),y)
        else: y=re.sub(r'((?:\w+(?:\([^()]*\))?(?:->|\.))+)%s\b(?! =[^=])'%a,lambda m:'(%s%s.v & %s)'%(m[1],f,B),y)
    return t[:i0]+'\n'+FW+y
def job(J):
    a,p=J; t=open(p).read(); b=b0=sc(t); best=t
    if b in (0,9.0): return a,b,b,0
    mn=9
    for rd in (0,1):
        for on in (0,1):
            x=conv(t,rd,on)
            if not x: continue
            z=sc(x); mn=min(mn,z)
            if z<b-1e-6: b=z; best=x
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
    return a,b0,b,mn
if __name__=='__main__':
    mx=float(sys.argv[1]); W=sys.argv[2:]; J=[]
    if not W: W=[f[:-4] for f in os.listdir('build/heron/uk') if f.endswith('.cpp') and re.search(r'\w ?: ?1[,;]',open('build/heron/uk/'+f).read())]
    for a in W:
        p='build/heron/uk/%s.cpp'%a
        if not os.path.exists(p): p='build/heron/uh/%s.cpp'%a
        if os.path.exists(p) and not os.path.exists('build/try/ti/done/%s.cpp'%a): J.append((a,p))
    print(len(J),flush=True); bad=0
    with Pool(int(os.environ.get('N','3'))) as P:
        for a,x,y,mn in P.imap_unordered(job,J):
            if mn==9.0: bad+=1
            if y<x: print('+' if y else 'EXACT',a,x,'->',y,flush=True)
    print('done, none compiled for',bad)
