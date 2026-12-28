"""fu.py MAX [ADDR...]: lifter-style bit fields (s->b456.b5 = 0) as a flag-word class: ((FW_*)&s->a456)->off(0x20) and s->a456 |= 0x20."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
FW='struct FW_ { u32 v; void off(u32 m) { v &= ~m; } void on(u32 m) { v |= m; } };\n'
P=re.compile(r'(\w+)->b(\d+)\.b(\d+) = ([01]);')
V=re.compile(r'\(\(volatile __typeof__\((\w+->b\d+)\)\*\)\(&\(\1\)\)\)->(b\d+) = ')
V2=re.compile(r'\(\(volatile __typeof__\((\w+->b\d+)\)\*\)&\(\1\)\)->(b\d+) = ')
def conv(t,on):
    t=V2.sub(r'\1.\2 = ',V.sub(r'\1.\2 = ',t))
    if not P.search(t): return None
    def f(m):
        b='0x%xu'%(1<<int(m[3]))
        if m[4]=='0': return '((FW_*)&%s->a%s)->off(%s);'%(m[1],m[2],b)
        return ('%s->a%s |= %s;' if on==0 else '((FW_*)&%s->a%s)->on(%s);' if on==1 else '%s->b%s.b'+m[3]+' = 1;//%s\n')%(m[1],m[2],b)
    x=P.sub(f,t); i=x.find('#include "wkc2.h"')+17
    return x[:i]+'\n'+FW+x[i:]
def job(J):
    a,p=J; t=open(p).read(); b=b0=sc(t); best=t
    for on in (0,1,2):
        x=conv(t,on)
        if not x: break
        z=sc(x)
        if z<b-1e-6: b=z; best=x
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
    return a,b0,b
if __name__=='__main__':
    W=sys.argv[2:]; J=[]
    if not W: W=sorted({f[:-4] for d in ('uk','uh') for f in os.listdir('build/heron/'+d) if f.endswith('.cpp')})
    for a in W:
        if os.path.exists('build/try/ti/done/%s.cpp'%a): continue
        for p in ('build/heron/uk/%s.cpp'%a,'build/heron/uh/%s.cpp'%a):
            if os.path.exists(p) and re.search(r'->b\d+\)*\.?-?>?b?\d*',open(p).read()) and '.b' in open(p).read(): J.append((a,p)); break
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','3'))) as P_:
        for a,x,y in P_.imap_unordered(job,J):
            if y<x: print('+' if y else 'EXACT',a,x,'->',y,flush=True)
    print('ALLDONE')
