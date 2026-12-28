# fld.py OUT FILE...: FIELD(T, p, N) through a struct member instead of an address sum
import sys,re,os; sys.path.insert(0,'tools/research/menu'); import vary
from loops import bal
from concurrent.futures import ThreadPoolExecutor
T='template<class T, int O> struct FO { char z[O]; T f; };\n#define FLD(T, p, o) (((FO<T, o>*)(p))->f)\n'
def fld(s,base=None):
    i=s.index('fn_@A(') if 'fn_@A(' in s else s.index('//BODY'); 
    h=re.search(r'(?m)^(extern "C" )?\w+\*? fn_(@A|\w{8})\((?=[^;]*\{)',s[s.index('//BODY'):]); k=s.index('//BODY')+h.start(); a,b=s[:k],s[k:]
    n=0; p=0
    while True:
        m=re.compile(r'\bFIELD\(').search(b,p)
        if not m: break
        e=bal(b,m.end()-1); q=re.search(r', (\d+)$',b[m.end():e])
        bs=b[m.end():e].split(',')[1].strip()
        if q and int(q[1])>0 and (base is None or bs==base): b=b[:m.start()]+'FLD('+b[m.end():]; n+=1; p=m.start()+4
        else: p=m.end()
    u=a.index('#include "wkc2.h"')+len('#include "wkc2.h"')+1; return (a[:u]+('' if 'struct FO ' in a else T)+a[u:]+b,n) if n else (s,0)
def forms(s):
    R=[]; t,n=fld(s)
    if n:
        R.append(('fld',t))
        B=sorted({x for x in re.findall(r'\bFIELD\([\w*]+, (\w+), \d+\)',s)})
        if len(B)>1 or t.count('FLD(')!=n+1:
            for x in B[:8]: R.append(('fld_'+x,fld(s,x)[0]))
    return R
def g(f):
    try:
        s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]; t,n=fld(s)
        if not n: return
        z0,z=vary.score(s)[0],vary.score(t)[0]; print(a,z0,z,n,flush=True)
        if z<z0:
            o='build/try/ti/done/' if z==0 else sys.argv[1]+'/'; os.makedirs(o,exist_ok=True); open(o+a+'.cpp','w').write(t)
    except Exception as e: print(f,repr(e)[:80],flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,sys.argv[2:]))
