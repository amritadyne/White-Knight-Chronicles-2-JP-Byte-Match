import sys,re,os
import mz7; from mz7 import *
F.clear()
from hc import hc
def rm(a):
    try: os.remove(os.environ['S']+'/hc_%s.json'%a)
    except OSError: pass
w=sys.argv[1:]
if 'b' in w:
  a='t->a = (s->f & 0x20) ? 1 : 2;'
  for ty in ('int','u8'):
      rm('00affbfc'); k0=ty+' k = fn_00b7798c(s->f & 0x9f);'
      sq2=[x.strip()+';' for x in mz5sq.replace('t->a = ((s->f & 0x20) == 0) + 1; ','').replace('t->c = fn_00b7798c(s->f & 0x9f); ','').rstrip(';').split(';')]
      hc('00affbfc','._Z1fP2TfPK2Sfj',SA+CF+'void f(Tf* t, const Sf* s, u32 o) { @@ }',['t->b = 0;',k0,a,'t->c = k;']+[x for x in sq2 if 't->b' not in x],20,constraint=lambda o:o.index(k0)<o.index('t->c = k;'))
if 'a' in w:
  A=[x.strip()+';' for x in 'p->x = 0; p->y = 0; p->w = 4096; p->h = 4096; p->n = 0.0f; p->f = 1.0f; p->o0 = 2048.0f; p->o1 = 2048.0f; p->o2 = 0.0f; p->o3 = 1.0f; p->s0 = 2048.0f; p->s1 = 2048.0f; p->s2 = 0.0f; p->s3 = 1.0f; p->sx = 0; p->sy = 0; p->sw = 4096; p->sh = 4096; p->c0 = 0; p->c1 = 0xffffff00; p->c2 = 0; p->c3 = 0; p->c4 = 0; p->c5 = 0'.split(';')]
  I=A[14:18]+A[18:]+A[:4]+A[4:14]; J=A[18:]+A[14:18]+A[:14]; K=A[18:]+A[:4]+A[14:18]+A[4:14]
  for o in (I,J,K,A[4:14]+A[18:]+A[:4]+A[14:18]):
    rm('00b82e10'); hc('00b82e10','._Z1fP2Vx',SA+flds+'void f(Vx* p) { @@ }',o,14)
