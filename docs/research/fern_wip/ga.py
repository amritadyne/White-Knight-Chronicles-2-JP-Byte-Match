"""ga.py MODULE ADDR SIG [seconds]: hill-climb over the choices MODULE.gen() makes.
gen() must take every decision through random.choice/random.shuffle of a passed G object (g.rc, g.sh)."""
import sys,os,random,time,importlib,re
from concurrent.futures import ProcessPoolExecutor
class G:
    def __init__(s,genes=None): s.g=list(genes or []); s.i=0; s.n=[]
    def pick(s,n):
        v=s.g[s.i]%n if s.i<len(s.g) else random.randrange(n)
        s.i+=1; s.n.append(v); return v
    def rc(s,l): return l[s.pick(len(l))]
    def sh(s,l):
        # identity when the genes are 0
        for i in range(len(l)-1): 
            k=s.pick(len(l)-i); x=l.pop(i+k); l.insert(i,x)
        return l
def ev(a):
    mod,addr,sig,genes,i=a
    import mab,sweep; m=importlib.import_module(mod); sweep.flags(os.environ.get('FL','-O3').split())
    g=G(genes); src=m.gen(g); mab.F.clear(); (mab.K(addr,sig.split(":")[0],sig.split(":")[1],src) if ":" in sig else mab.C(addr,sig,src))
    r=sweep.one((addr,20000+i,'',mab.F[addr][0][1])); return r[0],g.n,mab.F[addr][0][1],r[2]
def main():
    mod,addr,sig=sys.argv[1:4]; T=float(sys.argv[4]) if len(sys.argv)>4 else 600; S=os.environ['S']; W=int(os.environ.get('W','3'))
    t=time.time(); pop=[]; seen=set(); k=0
    with ProcessPoolExecutor(W) as ex:
        while time.time()-t<T:
            B=[]
            for _ in range(24):
                if len(pop)<8 or random.random()<.05: g=[]
                else:
                    g=list(random.choice(pop[:6])[1])
                    if random.random()<.25:
                        o=random.choice(pop[:6])[1]; c=random.randrange(len(g)); g=g[:c]+list(o[c:])
                    for _ in range(random.choice([1,1,2,3])): g[random.randrange(len(g))]=random.randrange(12)
                k+=1; B.append((mod,addr,sig,g,k%400))
            for r in ex.map(ev,B):
                if tuple(r[1]) in seen or r[0]>=900: continue
                seen.add(tuple(r[1])); pop.append(r[:3])
            pop.sort(key=lambda x:x[0]); q=[];d=set()
            for x in pop:
                if x[2] not in d: d.add(x[2]); q.append(x)
            pop=q[:30]
            if pop: open('%s/keep/ga_%s.cpp'%(S,addr),'w').write(pop[0][2])
            if pop and pop[0][0]==0:
                open('%s/hkok/%s.cpp'%(S,addr),'w').write(pop[0][2]); print('KEPT',addr); break
    print(addr,[x[0] for x in pop[:8]],k)
if __name__=='__main__': main()
