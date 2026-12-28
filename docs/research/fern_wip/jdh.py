from jd6 import *
t=open(S+'/hp/jd9.cpp').read(); init('00df32f0',t)
B0='m_164 = 0xffff; m_528 = 0; m_152 = 1.0f; m_208 = -1; m_205 = 0; m_156 = 0; m_200 = 0; m_220 = 0; m_148 = 0; m_160 = 0;'
B1=B0+' m_528 = 0;'; b=t.replace(B0,B1); st=B1[:-1].split('; ')
J=[]
V=['1','2','3','4','-1','0xffff','0x8000','0x80000000','0x3fffffff','0x10000','&m_136','&m_168','&m_176','&m_188','&m_212','&m_224','&m_512','&m_520','this','&m_528','&m_16']
for f in ('m_528','m_160','m_148','m_205','m_208','m_164','m_204'):
  for v in V:
    if '&' in v and f in('m_205','m_208','m_164','m_204'): continue
    if 'this'==v and f in('m_205','m_208','m_164','m_204'): continue
    for pos in (0,1,3,5,7,9,10):
      q=st[:]; q.insert(pos,'%s = (__typeof__(%s))%s'%(f,f,v if v[0]=='&' or v=='this' else '(u32)'+v)); J.append((t.replace(B0,'; '.join(q)+';'),(f,v,pos)))
R=ev(J,out='hp/jdh',top=7); raw(open(S+'/hp/jdh.cpp').read(),n=0,m=40)
print(sorted([(r[1],r[0],r[2]) for r in R])[:12])
