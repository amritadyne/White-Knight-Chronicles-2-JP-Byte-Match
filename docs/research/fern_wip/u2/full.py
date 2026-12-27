# full.py OUT NW SECONDS SEED LIST: whole file, counts at positions (A,M,F,E); logs every function that is off
from pad import *
import random,time
z=open(os.environ.get('SRC',S+'/dl_ffi/dl_mA.c')).read(); out,nw,T0,seed=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
FN=re.findall(r'(?m)^(?!static)[^\n#;=]*\bfn_(00b[9a][0-9a-f]{4})\([^;\n]*\) \{',z); FN=[os.environ['ONLY']] if 'ONLY' in os.environ else sorted(set(FN)); T={a:bat.target(a) for a in FN}
p=[re.search(r'static int chk_small\([^;\n]*\{',z).start(),len(z)]
def mk(q):
    r=[];o=0;n=0
    for x,c in zip(p,q): r.append(z[o:x]+''.join('extern int d%d;'%(n+k) for k in range(c))+'\n'); n+=c; o=x
    return ''.join(r)+z[o:]
def one(c):
    k,q=c; b=comp1((seed*100000+k,mk(q)))[1]; D={}
    for a in FN:
        x=b.get('.fn_'+a); s=bat.sc(T[a],bat.norm(bat.parse('\n'.join(x)))) if x else 9999
        if s and a!='00ba0988': D[a[3:]]=s
    return sum(D.values()),q,D
if __name__=='__main__':
    L=eval(sys.argv[5]); t=time.time(); f=open(out,'a')
    with ThreadPoolExecutor(nw) as ex:
        for i in range(0,len(L),nw*2):
            if time.time()-t>T0: break
            for s,q,D in ex.map(one,enumerate(L[i:i+nw*2],i)): f.write('%d\t%s\t%s\n'%(s,q,D)); f.flush()
