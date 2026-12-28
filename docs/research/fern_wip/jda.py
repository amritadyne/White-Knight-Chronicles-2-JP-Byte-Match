from jd6 import *; from cds import *
import itertools
t=open(S+'/hp/jd9.cpp').read(); init('00df32f0',t)
sm=['Sm','Sm2','Sm3']
def P(n): # partitions as class assignment
  return [('Sm','Sm','Sm'),('Sm','Sm','Sm2'),('Sm','Sm2','Sm'),('Sm','Sm2','Sm2'),('Sm','Sm2','Sm3')]
body='Ar() : d(0), n(0), c(0x80000000) {}'
sb=['() : d(0), n(0), c(0x8000) {}','() { d = 0; n = 0; c = 0x8000; }','() { d = 0; c = 0x8000; n = 0; }','() : c(0x8000) { d = 0; n = 0; }','() { n = 0; c = 0x8000; d = 0; }']
J=[]
for p in P(3):
  for a in ('Ar','Ar2'):
    for x in sb:
      for mt in ('u8 m_0; float m_4, m_8;','u32 m_0; float m_4, m_8;'):
        u=t.replace('Sm m_168;',p[0]+' m_168;').replace('Sm2 m_512;',p[1]+' m_512;').replace('Sm3 m_520;',p[2]+' m_520;').replace('Ar2 m_188;',a+' m_188;').replace('() : d(0), n(0), c(0x8000) {}',x).replace('u8 m_0; float m_4, m_8;',mt)
        J.append((u,(p,a,sb.index(x),mt[:3])))
ev(J,out='hp/jda',top=8); raw(open(S+'/hp/jda.cpp').read(),n=0,m=40)
