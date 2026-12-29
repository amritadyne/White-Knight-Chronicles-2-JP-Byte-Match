# ord.py ADDR 'start text' 'end text' SECS : hill-climb the order of the ;-separated statements between two markers
exec(open('/tmp/claude-0/h1516.py').read().split("def srch")[0])
import random,time,sys
ad,a,e,T=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]); fn=f'build/heron/uk/{ad}.cpp'; s=open(fn).read()
i=s.rindex(a)+len(a); j=s.index(e,i); L=[x.strip()+';' for x in s[i:j].split(';') if x.strip()]
mk=lambda o:s[:i]+' '+' '.join(o)+' '+s[j:]
best=sc(s); o=L; t0=time.time(); random.seed(int(t0)); first=best; n=0
while time.time()-t0<T and best:
  C=[]
  for _ in range(20):
    p=list(o)
    for _ in range(random.choice((1,1,1,2,3))):
      k=random.randrange(len(p)); m=random.choice([1,1,2,3,4,6]); x=p[k:k+m]; del p[k:k+m]
      if random.random()<.15: x.reverse()
      b=random.randrange(len(p)+1); p[b:b]=x
    C.append(p)
  with ThreadPoolExecutor(4) as ex: r=min(zip(ex.map(lambda q:sc(mk(q)),C),range(20)))
  n+=20
  if r[0]<=best: best=r[0]; o=C[r[1]]
print(ad,first,best,n,' '.join(o))
if best<=first: open(fn,'w').write(mk(o))
