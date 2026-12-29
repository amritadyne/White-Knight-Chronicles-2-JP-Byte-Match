import sys,re; sys.path.insert(0,'build/heron'); from nsc import *
s=open('/tmp/claude-0/s/ebf.cpp').read(); s=s.replace('// for:','// for:',1)
import itertools
def sc(x): return ns(x)
A0=re.search(r'case 0: (\{.*?\} )break;',s)[1]; A1=re.search(r'case 1: (\{.*?\} )break;',s)[1]
T=[('s16 k34',),('short k34',),]
R=[]
for nm,rep in [('base',lambda x:x),('s16',lambda x:x.replace('u16 k32, k34;','short k32, k34;')),('F f u',lambda x:x.replace('struct F { int a, b; };','struct F { u32 a, b; };')),('bool a',lambda x:x.replace('struct F { int a, b; };','struct F { bool a; int b; };')),('enum',lambda x:x.replace('u16 k32, k34;','u16 k32; enum : short;')),('bf',lambda x:x.replace('u16 k32, k34;','u32 k32:16, k34:16;')),('struct',lambda x:x.replace('u16 k32, k34;','struct { u16 k32, k34; };')),('vol',lambda x:x.replace('u16 k32, k34;','u16 k32; volatile u16 k34;'))]:
  y=rep(s)
  for a,b in [(A0,A1),
   ('{ F f = { 1, q->k8 }; s->k34 = 37; s->k36 = f; n = 4; s->k36.b = s->k20->k40->k1792; } ','{ s->k34 = 36; s->k36.a = 0; s->k36.b = g_011b33c8[s->k20->k40->k1796]; n = 1; } '),
   ('{ s->k34 = 37; F* f = &s->k36; f->a = 1; f->b = q->k8; n = 4; f->b = s->k20->k40->k1792; } ','{ s->k34 = 36; F* f = &s->k36; f->a = 0; f->b = g_011b33c8[s->k20->k40->k1796]; n = 1; } '),
   ('{ u16 t = 37; int e = 1; s->k34 = t; s->k36.a = e; s->k36.b = q->k8; n = 4; s->k36.b = s->k20->k40->k1792; } ','{ u16 t = 36; s->k34 = t; s->k36.a = 0; s->k36.b = g_011b33c8[s->k20->k40->k1796]; n = 1; } ')]:
    z=y.replace(A0,a).replace(A1,b); print(nm,ns(z),a[:50])
