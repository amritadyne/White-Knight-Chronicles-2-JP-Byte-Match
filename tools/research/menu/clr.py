# clr.py OUT FILE...: bit clears on the whole word (x &= ~m) in place of one-bit fields
import sys,re,os; sys.path.insert(0,'tools/research/menu'); import vary
from concurrent.futures import ThreadPoolExecutor
def forms(s):
    c=lambda p,x:re.sub(r'(\w+)->b(\d+)\.b(\d+) = %s;'%p,lambda m:x%(m[1],m[2],1<<int(m[3])),x and s)
    a=c('0','%s->a%s &= ~%d;'); R=[('clr',a)]
    s0=s; b=re.sub(r'(\w+)->b(\d+)\.b(\d+) = (?:1|true);',lambda m:'%s->a%s |= %du;'%(m[1],m[2],1<<int(m[3])),a); R.append(('clr+set',b))
    b=re.sub(r'(\w+)->b(\d+)\.b(\d+) = (?:1|true);',lambda m:'%s->a%s |= %du;'%(m[1],m[2],1<<int(m[3])),s); R.append(('set',b))
    return [(n,t) for n,t in R if t!=s]
def g(f):
    try:
        s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]; z0=vary.score(s)[0]; F=forms(s)
        if not F: return
        z,n,t=min(((vary.score(t)[0],n,t) for n,t in F),key=lambda q:q[0]); print(a,z0,z,n,flush=True)
        if z<z0:
            o='build/try/ti/done/' if z==0 else sys.argv[1]+'/'; os.makedirs(o,exist_ok=True); open(o+a+'.cpp','w').write(t)
    except Exception as e: print(f,repr(e)[:80],flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,sys.argv[2:]))
