import subprocess,random,re,sys,os
from concurrent.futures import ThreadPoolExecutor
src=open(sys.argv[1]).read(); fn=sys.argv[2]; flags=sys.argv[4:] 
mm=re.search(r'(%s\([^)]*\)[^{]*\{\n)(.*?)(\n\})'%fn,src,re.S); stm=mm.group(2).split('\n')
def score(order,k):
    t=src[:mm.start(2)]+'\n'.join(stm[i] for i in order)+src[mm.end(2):]
    f='build/try/hc/hl_%d.cpp'%k; open(f,'w').write(t)
    r=subprocess.run(['python3','tools/try.py',f]+flags,capture_output=True,text=True).stdout
    p=re.findall(r'([\d.]+)%',r); return (min(float(x) for x in p) if p else 0,order,t)
cur=score(list(range(len(stm))),99); print(cur[0])
n=len(stm); seen=set()
with ThreadPoolExecutor(8) as ex:
  for it in range(int(sys.argv[3])):
    neigh=[]
    for i in range(n):
        for j in range(n):
            if i==j: continue
            o=cur[1][:]; x=o.pop(i); o.insert(j,x)
            if tuple(o) not in seen: seen.add(tuple(o)); neigh.append(o)
    res=list(ex.map(lambda x: score(x[1],x[0]%32), enumerate(neigh)))
    b=max(res,key=lambda r:r[0])
    print(it,b[0],len(neigh),flush=True)
    if b[0]<=cur[0]: break
    cur=b
    if cur[0]==100: break
open('build/try/hc/hill_best.cpp','w').write(cur[2]); print('best',cur[0])
