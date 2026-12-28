from in1 import *; import gmk,random; random.seed(2)
b=open(S+'/hp/in1.cpp').read(); init('00d1c410',b)
b0=b.replace('TM->fr1(','TM->fst(')
toks=[m.start() for m in re.finditer(r'TM->fst\(',b0)]; T=gmk.TG
print(len(toks),b0.count('fr1'))
def sub(x,pick):
  for k in reversed(range(len(toks))):
    if pick>>k&1: x=x[:toks[k]]+'TM->fr1('+x[toks[k]+8:]
  return x
adds=[l for l in T if l.startswith('add r27')]
def f(q):
  try: O=O_(sub(b0,q))
  except Exception: return (9999,99,q)
  A=[l for l in O if l.startswith('add r27')]; return (cnt(T,O),sum(x!=y for x,y in zip(A,adds)),q)
Q=[0]+[1<<k for k in range(len(toks))]+[(1<<i)|(1<<j) for i in range(len(toks)) for j in range(i)]
with ThreadPoolExecutor(4) as p: R=sorted(p.map(f,Q),key=lambda r:(r[1],r[0]))
print([(r[0],r[1],bin(r[2])) for r in R[:10]]); c=[r for r in R if r[1]==R[0][1]][0]; b1=sub(b0,c[2])
J=[(pad(re.sub(r'extern "C" void stub_lcp.*?\n','',b1),k),k) for k in range(0,130)]
ev(J,out='hp/in2',top=4); s=open(S+'/hp/in2.cpp').read(); raw(s,n=0,m=20)
