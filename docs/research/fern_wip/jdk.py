from jd6 import *
import itertools
t=open(S+'/hp/jd9.cpp').read(); init('00df32f0',t)
B0='m_164 = 0xffff; m_528 = 0; m_152 = 1.0f; m_208 = -1; m_205 = 0; m_156 = 0; m_200 = 0; m_220 = 0; m_148 = 0; m_160 = 0;'
B1=B0+' m_528 = 0;'; b=t.replace(B0,B1); W=': Wb(s, 1) {'
J=[]
I={'m_136':['Mt()'],'m_168':['Sm()'],'m_176':['Ar()'],'m_188':['Ar2()'],'m_212':['Sp()'],'m_512':['Sm2()'],'m_520':['Sm3()'],'m_224':['Mk()']}
for k,v in I.items(): J.append((b.replace(W,': Wb(s, 1), %s(%s) {'%(k,v[0])),('cp',k)))
for k,v in I.items(): J.append((b.replace(W,W+' %s = %s;'%(k,v[0])),('as',k)))
for k,v in I.items(): J.append((b.replace(B1,B1+' %s = %s;'%(k,v[0])),('asl',k)))
# single-value writers
for f,vals in (('m_212.m_6','012345'),('m_212.m_7','023'),('m_205','123'),('m_204','0123'),('m_208','0123'),('m_136.m_0','0123')):
  for v in vals:
    for x in ('%s = %s; '%(f,v),):
      J.append((b.replace(W,W+' '+x),(f,v,'first'))); J.append((b.replace(B1,B1+' '+x),(f,v,'last')))
SP='Sp() : m_0(0), m_4(0), m_6(3), m_7(1) {}'
import itertools as it
fs=[('m_0','0'),('m_4','0'),('m_6','3'),('m_7','1')]
for p in it.permutations(fs):
  J.append((b.replace(SP,'Sp() { '+' '.join('%s = %s;'%x for x in p)+' }'),('spb',)+tuple(x[0] for x in p)))
  J.append((b.replace(SP,'Sp() : m_0(0), m_4(0), m_6(0), m_7(0) { '+' '.join('%s = %s;'%x for x in p)+' }'),('spz',)+tuple(x[0] for x in p)))
R=ev(J,out='hp/jdk',top=7); raw(open(S+'/hp/jdk.cpp').read(),n=0,m=40)
print(sorted([(r[1],r[0],r[2]) for r in R])[:8])
