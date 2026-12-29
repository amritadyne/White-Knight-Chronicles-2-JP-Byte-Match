# cperm.py ADDR SECS [flags]: tries permutations of the "case N:" blocks (line starts) of draft; scores by nsc (register-blind)
exec(open('/tmp/claude-0/nm.py').read().split("def FM")[0]) if 0 else None
exec(open('/tmp/claude-0/h1516.py').read().split("def srch")[0])
import re,random,sys,time
ad,T=sys.argv[1],float(sys.argv[2]); fn=f'build/heron/uk/{ad}.cpp'; s=open(fn).read()
if len(sys.argv)<=3:
  s2=re.sub(r'\s(case \d+:)',r'\n\1',s)
i=s2.index('\ncase'); j=s2.rindex('} return 0;')
b=s2[i:j]; L=[x for x in re.split(r'(?=^case )',b,flags=re.M) if x.strip()]
mk=lambda o:s2[:i]+'\n'+'\n'.join(x.strip() for x in o)+' '+s2[j:]
best=sc(s2); first=best; o=L; t0=time.time(); random.seed(1); seen=set()
num=sorted(L,key=lambda x:int(re.match(r'\s*case (\d+)',x).group(1)))
Q=[num,num[::-1]]
while time.time()-t0<T and best:
  C=Q; Q=[]
  while len(C)<16:
    p=list(o)
    for _ in range(random.choice((1,1,2,3))):
      a=p.pop(random.randrange(len(p))); p.insert(random.randrange(len(p)+1),a)
    k=''.join(p)
    if k in seen and random.random()<.98: continue
    seen.add(k); C.append(p)
  R=list(pool.map(sc,[mk(c) for c in C])) if 'pool' in globals() else [sc(mk(c)) for c in C]
  m=min(R)
  if m<=best:
    if m<best: print(m,[re.match(r'\s*case (\d+)',x).group(1) for x in C[R.index(m)]],flush=True)
    best=m; o=C[R.index(m)]
print(ad,first,best)
if best<first: open(fn,'w').write(mk(o))
