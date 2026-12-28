from jd6 import *
t=open(S+'/hp/jd9.cpp').read(); init('00df32f0',t)
B0='m_164 = 0xffff; m_528 = 0; m_152 = 1.0f; m_208 = -1; m_205 = 0; m_156 = 0; m_200 = 0; m_220 = 0; m_148 = 0; m_160 = 0;'
B1=B0+' m_528 = 0;'
for x in ('m_212.m_6 = 3; '+B1,'m_160 = (void*)s; '+B1,'m_16 = s; '+B1): print('--',x[:20]); raw(t.replace(B0,x),n=0,m=40)
J=[]; b=t.replace(B0,B1); SP='Sp() : m_0(0), m_4(0), m_6(3), m_7(1) {}'; assert SP in b
for a in ('m_0(0)','m_4(0)','m_6(3)','m_7(1)'):
  for v in ('0','1','2','3','4','-1','x'):
    for pl in range(2):
      n=a[:3]; w=n+' = '+a[4]+';'
      for bd in ([w],[n+' = '+a[4]+'; '+n+' = '+a[4]+';']):
        q=SP.replace(a,'%s(%s)'%(n,v)) if v!='x' else SP.replace(', '+a,'').replace(a+', ','')
        J.append((b.replace(SP,q.replace('{}','{ '+bd[0]+' }')),(a,v)))
for f in ('m_224','m_200','m_220','m_148','m_160','m_156'):
  for v in ('(void*)3','(void*)-1','(void*)0x8000','(void*)0x80000000','(void*)16','(void*)&m_176','(void*)&m_168'):
    if f=='m_224': continue
    for pos in (0,10):
      q=B1[:-1].split('; '); q.insert(pos,'%s = %s'%(f,'(u32)'+v if f=='m_156' else v)); J.append((t.replace(B0,'; '.join(q)+';'),(f,v,pos)))
ev(J,out='hp/jdf',top=5); raw(open(S+'/hp/jdf.cpp').read(),n=0,m=40)
