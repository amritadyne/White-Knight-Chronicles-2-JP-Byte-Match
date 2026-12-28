import sys,os; from crf import *; import gmk; from ppfix import fix; from collections import Counter
L=[l.split() for l in open(S+'/best.txt') if len(l.split())>3]; L=[x for x in L if int(x[1])<=12][:210]; C=Counter()
Q=set(l.split()[0] for l in open(S+'/m_now.txt'))
for x in L[::3]:
  a=x[0]
  if a in Q: C['matched']+=1; continue
  f=[p for p in (S+'/best/%s.cpp'%a,S+'/'+x[2]) if os.path.exists(p)]
  if not f: C['nofile']+=1; continue
  try:
    b=fix(open(f[0]).read()); gmk.FL[:]=x[3:]; init(a,b); X=sites(b); O=O_(b); C[('ok',min(len(X),6))]+=1; 
    if len(X)>2 and C['sh']<3: C['sh']+=1; print(a,x[1],cnt(gmk.TG,O),[z[3] for z in X][:8]); raw(b,n=0,m=8)
  except Exception as e: C['err '+str(e)[:30]]+=1
print(C)
