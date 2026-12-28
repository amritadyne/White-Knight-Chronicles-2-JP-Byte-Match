from jd6 import *; from cds import *
t=open(S+'/hp/jd7.cpp').read()
B0='m_164 = 0xffff; m_528 = 0; m_152 = 1.0f; m_208 = -1; m_205 = 0; m_156 = 0; m_200 = 0; m_220 = 0; m_148 = 0; m_160 = 0;'
init('00df32f0',t); assert B0 in t
I0='En::En(const Sh* s) : Wb(s, 1) {'
mem={'m_148':'0','m_152':'1.0f','m_156':'0','m_160':'0','m_164':'0xffff','m_200':'0','m_205':'0','m_208':'-1','m_220':'0','m_528':'0'}
st=dict((x.split(' = ')[0],x) for x in B0[:-1].split('; '))
import itertools,random
random.seed(5); J=[]
ks=list(mem)
def mk(il,bd): return t.replace(I0,'En::En(const Sh* s) : Wb(s, 1)'+''.join(', %s(%s)'%(k,mem[k]) for k in ks if k in il)+' {').replace(B0,' '.join(st[k]+';' for k in bd))
for r in range(0,11):
  for il in itertools.combinations(ks,r):
    bd=[k for k in ks if k not in il]; J.append((mk(il,bd),(il,'mem')))
print(len(J))
ev(J[:1024],out='hp/jd8',top=8); raw(open(S+'/hp/jd8.cpp').read(),n=0,m=40)
