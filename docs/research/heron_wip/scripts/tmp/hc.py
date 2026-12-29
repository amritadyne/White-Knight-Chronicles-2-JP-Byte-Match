# hc.py ADDR 'start' 'end' SECS : statement-order descent with the register-blind score (nsc)
import sys,re,random,time; sys.path.insert(0,'build/heron'); from nsc import *
from multiprocessing import Pool
ad,a,e,T=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]); fn=f'build/heron/uk/{ad}.cpp'; s=open(fn).read()
i=s.rindex(a)+len(a); j=s.index(e,i) if e else len(s); L=[x.strip()+';' for x in s[i:j].split(';') if x.strip()]
mk=lambda o:s[:i]+' '+' '.join(o)+' '+s[j:]
def mv(o):
    p=list(o)
    for _ in range(random.choice((1,1,1,2,3))):
      k=random.randrange(len(p)); m=random.choice([1,1,2,3,4,6]); x=p[k:k+m]; del p[k:k+m]
      if random.random()<.15: x.reverse()
      b=random.randrange(len(p)+1); p[b:b]=x
    return p
if __name__=='__main__':
    best=first=ns(s); o=L; t0=time.time(); P=Pool(4)
    while time.time()-t0<T and best:
        C=[mv(o) for _ in range(32)]; S=P.map(ns,[mk(c) for c in C]); k=min(range(32),key=lambda q:S[q])
        if S[k]<=best:
            if S[k]<best: print(S[k],flush=True); open(fn,'w').write(mk(C[k]))
            best=S[k]; o=C[k]
    print(ad,first,best); print(' '.join(o)[:1500])
