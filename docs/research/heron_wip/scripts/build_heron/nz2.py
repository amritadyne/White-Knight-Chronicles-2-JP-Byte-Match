# nz2.py SECS ADDR...: hill-climb over header spellings AND body noise (dead temporaries, casts) to flip compare orders
import sys,random,time,re
from concurrent.futures import ThreadPoolExecutor
src=open('/tmp/claude-0/hdr.py').read().split("if __name__")[0]; exec(src)
import os
T=float(sys.argv[1]); W=int(os.environ.get('W','3'))
def mods(b,ad):
  M=[]
  i=b.rindex('fn_'+ad) if ('fn_'+ad) in b else 0
  k=b.index('{',i)
  for m in re.finditer(r'(?<=[;{}]) (?=[\w*(])',b[k:]):
    p=k+m.start()
    if re.match(r' (else|while|case|default)\b',b[p:p+9]): continue
    for z in (' int zz@ = 0;',' u32 zz@ = 1;',' { u32 zz@ = 0; zz@++; }'): M.append((p,p,z))
  for m in re.finditer(r'\.ok\(\)',b[k:]): M.append((k+m.start(),k+m.end(),'.p != 0'))
  for m in re.finditer(r'!(\w[\w.>-]*)\.ok\(\)',b[k:]): M.append((k+m.start(),k+m.end(),m[1]+'.p == 0'))
  for m in re.finditer(r'\b(\w+)->',b[k:]): M.append((k+m.start(),k+m.end(),'(&*'+m[1]+')->'))
  for m in re.finditer(r'(?<=[(,=]) ?0(?=[,);])',b[k:]): M.append((k+m.start(),k+m.end(),' (0, 0)'))
  for m in re.finditer(r'= R20\(\)',b[k:]): M.append((k+m.start(),k+m.end(),'= (R20())'))
  return M
def app(b,ms):
  e=None; n=0
  for a,z,r in sorted(ms,reverse=True):
    if e is not None and z>e: continue
    n+=1; b=b[:a]+r.replace('@',str(n))+b[z:]; e=a
  return b
for ad in sys.argv[2:]:
  fn='build/heron/uk/%s.cpp'%ad; s=open(fn).read()
  if 'struct RBs' not in s or 'typedef Rf<2> R20;' not in s: print(ad,'no header'); continue
  j=s.index('struct RBs'); k=s.index('typedef Rf<2> R20;'); A,H0,B=s[:j],s[j:k],s[k:]
  M=mods(B,ad); random.seed(ad); t0=time.time(); f0=best=sc(s); cur=(None,()); n=0
  def tx(c): return A+(H0 if c[0] is None else mk(c[0]))+app(B,[M[i] for i in c[1]])
  while time.time()-t0<T and best:
    C=[]
    for _ in range(18):
      h,ms=cur; ms=set(ms); r=random.random()
      if r<.45:
        h=list(h or [0]*len(K)); q=random.randrange(len(K)); h[q]=random.randrange(len(D[K[q]])); h=tuple(h)
      if r>.3 and M:
        for _ in range(random.choice((1,1,2,3))):
          x=random.randrange(len(M)); ms^={x}
      if ms and random.random()<.2: ms.discard(random.choice(sorted(ms)))
      C.append((h,tuple(sorted(ms))))
    with ThreadPoolExecutor(W) as ex: R=list(zip(ex.map(lambda c:sc(tx(c)),C),C))
    n+=len(C); r=min(R,key=lambda x:(x[0],len(x[1][1])))
    if r[0]<=best: best,cur=r
  if best<f0: open(fn,'w').write(tx(cur))
  print(ad,f0,best,n,cur,flush=True)
