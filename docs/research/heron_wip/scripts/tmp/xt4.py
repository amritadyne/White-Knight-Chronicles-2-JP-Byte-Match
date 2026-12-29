import sys,re; sys.path.insert(0,'build/heron'); from nsc import *
s=open('/tmp/claude-0/s/ebf.cpp').read(); s=s.replace('// for:','// for:',1)
import itertools
def sc(x): return ns(x)
A0=re.search(r'case 0: (\{.*?\} )break;',s)[1]; A1=re.search(r'case 1: (\{.*?\} )break;',s)[1]
T=[('s16 k34',),('short k34',),]

B=[('{ u16 t = 37; int e = 1; s->k34 = t; s->k36.a = e; s->k36.b = q->k8; n = 4; s->k36.b = s->k20->k40->k1792; } ','{ u16 t = 36; s->k34 = t; s->k36.a = 0; s->k36.b = g_011b33c8[s->k20->k40->k1796]; n = 1; } ')]
best=(9**9,)
for bf in ['u32 k32:16, k34:16;','u32 k32:16; u32 k34:16;','int k32:16, k34:16;','u16 k32; u16 k34:16;','u16 k32:16, k34:16;']:
  y=s.replace('u16 k32, k34;',bf)
  for c0 in itertools.permutations(['s->k34 = 37;','s->k36.a = 1;','s->k36.b = q->k8;','n = 4;'],4):
   for c1 in (['s->k34 = 36;','s->k36.a = 0;'],['s->k36.a = 0;','s->k34 = 36;']):
    z=y.replace(A0,' '.join(c0)+' s->k36.b = s->k20->k40->k1792; ').replace(A1,' '.join(c1)+' s->k36.b = g_011b33c8[s->k20->k40->k1796]; n = 1; '); v=(ns(z),bf,c0,c1)
    if v[0]<best[0]: best=v; print(v,flush=True); open('/tmp/claude-0/s/ebfb.cpp','w').write(z)
