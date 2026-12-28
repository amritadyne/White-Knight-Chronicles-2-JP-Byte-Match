from jd6 import *
t=open(S+'/hp/jd9.cpp').read(); init('00df32f0',t)
B0='m_164 = 0xffff; m_528 = 0; m_152 = 1.0f; m_208 = -1; m_205 = 0; m_156 = 0; m_200 = 0; m_220 = 0; m_148 = 0; m_160 = 0;'
st=B0[:-1].split('; ')
X=st+['m_224.m_280 = 0','m_168.d = 0','m_168.n = 0','m_168.c = 0x8000','m_176.d = 0','m_176.n = 0','m_176.c = 0x80000000','m_188.d = 0','m_188.n = 0','m_188.c = 0x80000000','m_212.m_0 = 0','m_212.m_4 = 0','m_212.m_6 = 3','m_212.m_7 = 1','m_512.d = 0','m_512.n = 0','m_512.c = 0x8000','m_520.d = 0','m_520.n = 0','m_520.c = 0x8000','m_136.m_4 = 0.5f','m_136.m_8 = 0.4f','m_24 = 0','m_16 = s','m_32 = 1']
J=[]
for x in X:
  for pos in range(11):
    q=st[:]; q.insert(pos,x); J.append((t.replace(B0,'; '.join(q)+';'),(x,pos)))
ev(J,out='hp/jdd',top=7); raw(open(S+'/hp/jdd.cpp').read(),n=0,m=40)
