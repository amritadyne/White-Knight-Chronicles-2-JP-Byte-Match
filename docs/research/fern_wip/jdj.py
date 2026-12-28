from jd6 import *
import itertools
t=open(S+'/hp/jd9.cpp').read(); init('00df32f0',t)
B0='m_164 = 0xffff; m_528 = 0; m_152 = 1.0f; m_208 = -1; m_205 = 0; m_156 = 0; m_200 = 0; m_220 = 0; m_148 = 0; m_160 = 0;'
B1=B0+' m_528 = 0;'; b=t.replace(B0,B1); st=B1[:-1].split('; ')
J=[]; G=['m_200','m_220','m_148','m_160','m_528','m_156']
for r in (2,3,4,5):
  for c in itertools.combinations(G,r):
    for pos in (0,1,3):
      q=st[:]
      for f in c: q.insert(pos,'%s = (__typeof__(%s))(u32)s'%(f,f))
      J.append((t.replace(B0,'; '.join(q)+';'),(c,pos)))
for f in G:
  J.append((t.replace(B0,'if (s) %s = (__typeof__(%s))(u32)s; '%(f,f)+B1),('if',f)))
  J.append((t.replace(B0,'%s = s ? (__typeof__(%s))(u32)s : 0; '%(f,f)+B1),('ifn',f)))
ev(J,out='hp/jdj',top=7); raw(open(S+'/hp/jdj.cpp').read(),n=0,m=40)
