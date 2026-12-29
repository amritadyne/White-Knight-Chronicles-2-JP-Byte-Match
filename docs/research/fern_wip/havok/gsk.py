import os,subprocess,itertools,re
S=os.environ['S']; s=open(S+'/hp/so_00dbd414.cpp').read(); X='_00dbd414'
s=s.replace('Fa%s* m_64; }'%X,'<R> }')
A=['m_116 = i.m_0; m_120 = true; m_121 = t;','m_116 = i.m_0; m_121 = t; m_120 = true;','m_121 = t; m_116 = i.m_0; m_120 = true;','m_120 = true; m_116 = i.m_0; m_121 = t;','m_120 = true; m_121 = t; m_116 = i.m_0;','m_121 = t; m_120 = true; m_116 = i.m_0;']
R=[('Fa%s* m_64;'%X,'i.m_64->'),('struct RP { Fa%s* p; Fa%s* operator->() const { return p; } } m_64;'%(X,X),'i.m_64->'),('Fa%s* m_64; Fa%s* const& gp() const { return m_64; }'%(X,X),'i.gp()->'),('Fa%s* m_64;'%X,'pp->')]
from concurrent.futures import ThreadPoolExecutor
def go(x):
  (ri,(r,u)),(ai,a)=x
  t=s.replace('<R>',r).replace('i.m_64->',u).replace(A[0],a)
  if u=='pp->': t=t.replace('m); Ty%s t ='%'','m); Fa%s* const* const pq = &i.m_64; Ty t ='%X).replace('pp->','(*pq)->')
  f='build/try/gk_%d%d.cpp'%(ri,ai); open(f,'w').write(t)
  o=subprocess.run(['python3','tools/try.py',f,'-O3','-fno-strict-aliasing','-fno-exceptions'],capture_output=True,text=True).stdout
  return ri,ai,o.strip()[-60:]
with ThreadPoolExecutor(3) as p:
  for r in p.map(go,itertools.product(enumerate(R),enumerate(A))): print(r)
