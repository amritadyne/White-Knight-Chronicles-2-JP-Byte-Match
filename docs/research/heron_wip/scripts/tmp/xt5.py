import sys,re; sys.path.insert(0,'build/heron'); from nsc import *
s=open('/tmp/claude-0/s/ebfb.cpp').read(); s=s.replace('// for:','// for:',1)
import itertools
def sc(x): return ns(x)

A1=re.search(r'case 1: (.*?) break;',s)[1]
F=['int i = s->k20->k40->k1796; s->k36.b = g_011b33c8[i];','B* b = s->k20->k40; s->k36.b = g_011b33c8[b->k1796];','const int* t = g_011b33c8; s->k36.b = t[s->k20->k40->k1796];','int v = g_011b33c8[s->k20->k40->k1796]; s->k36.b = v;','A* a = s->k20; s->k36.b = g_011b33c8[a->k40->k1796];']
for f in F:
  P=[x+';' for x in f.split('; ')]; P[-1]=P[-1][:-1]
  P=[x.replace(';;',';') for x in P]
  for q in itertools.permutations(P+['s->k34 = 36;','s->k36.a = 0;','n = 1;']):
    if len(P)>1 and q.index(P[0])>q.index(P[1]): continue
    z=s.replace(A1,'{ '+' '.join(q)+' }'); v=ns(z)
    if v<6010: print(v,q,flush=True); open('/tmp/claude-0/s/ebfc.cpp','w').write(z)
    if v==0: sys.exit()
