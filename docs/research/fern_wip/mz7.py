import sys,re,os
import mz6; from mz6 import *
B={k:list(v) for k,v in F.items()}
def body(s): return s.split('\n// as')[0].split('nop\\n");\n')[-1].replace('#include "wkc2.h"\n','')
F.clear()
mz5sq='t->b = 0; t->c = fn_00b7798c(s->f & 0x9f); t->a = ((s->f & 0x20) == 0) + 1; t->d = 1; t->e = 0; t->o = o; t->r = s->r; t->g = 0; t->k0 = 2; t->h = 0; t->i = 0; t->k1 = 0; t->w = s->w; t->h2 = s->h; t->v1 = 0; t->y1 = 64; t->z0 = 0; t->q0 = 64; t->z1 = 0; t->q1 = 64; t->z2 = 0; t->q2 = 64; t->y0 = 0; t->v0 = 0;'
from mam import main
from hc import hc
P=[]
for _,s in B['00b691ec']:
    s=body(s)
    P.append(s.replace('eq(k, &n->k)','eq(&n->k, k)')); P.append(s.replace('if (a->n != b->n)','if (b->n != a->n)')); P.append(s.replace('u32 r = a->n & 7; u32 m = a->n >> 3;','u32 r = b->n & 7; u32 m = b->n >> 3;'))
    P.append(s.replace('if (a->n != b->n) return false;','u32 w = a->n; if (w != b->n) return false;').replace('u32 r = a->n & 7; u32 m = a->n >> 3;','u32 r = w & 7; u32 m = w >> 3;'))
C('00b691ec','P1NPK2Ky',*P)
P=[]
for _,s in B['00af37ec']:
    s=body(s); P.append(s.replace('u32 a, b, c, d;','int a, b, c, d;').replace('u32 al(u32 x)','int al(int x)').replace('u32 t','int t').replace('u32 h','int h')); 
for e in ('s.c * 16 + (al(s.b * 4) + (s.b * 48 + s.c * 32) + s.d * 16)','al(s.b * 4) + (s.b * 48 + s.c * 32) + s.d * 16 + s.c * 16','s.b * 48 + s.c * 32 + al(s.b * 4) + s.d * 16 + s.c * 16'):
  for ty in ('int','u32'):
   for f in ('u32 a, b, c, d;','int a, b, c, d;'):
    P.append((SA+E1+E2%'inline Sz() { a = b = c = d = 0; }').replace('u32 al(u32 x)',ty+' al('+ty+' x)').replace('u32 a, b, c, d;',f)+'Bk* f(void* o) { Sz s; fn_00aea3a0(o, &s); s.c++; Bk* p = new Bk(al(%s), s.a); fn_00af35d8(p, o, 0); fn_00b6b9e4(p); return p; }'%e)
C('00af37ec','Pv',*P)
P=[]
for _,s in B['00b5eab8']:
    s=body(s)
    for f in (lambda s:s.replace('u32 k =','int k ='),lambda s:s.replace('u32 al(u32 x)','int al(int x)'),lambda s:s.replace('u32 al(u32 x)','int al(int x)').replace('u32 k =','int k =').replace('u32 n;','int n;').replace(', &n)',', (u32*)&n)'),lambda s:s.replace('u32 fn_00b5df7c','int fn_00b5df7c').replace('u32 k =','int k =').replace('u32 q','int q')):
        P.append(f(s))
C('00b5eab8','Pv',*P)
if __name__=='__main__':
  w=sys.argv[1:]
  if not w or w[0][0]=='0': main()
  if 'a' in w: hc('00b82e10','._Z1fP2Vx',SA+flds+'void f(Vx* p) { @@ }',[x.strip()+';' for x in 'p->x = 0; p->y = 0; p->w = 4096; p->h = 4096; p->n = 0.0f; p->f = 1.0f; p->o0 = 2048.0f; p->o1 = 2048.0f; p->o2 = 0.0f; p->o3 = 1.0f; p->s0 = 2048.0f; p->s1 = 2048.0f; p->s2 = 0.0f; p->s3 = 1.0f; p->sx = 0; p->sy = 0; p->sw = 4096; p->sh = 4096; p->c0 = 0; p->c1 = 0xffffff00; p->c2 = 0; p->c3 = 0; p->c4 = 0; p->c5 = 0'.split(';')],35)
  if 'b' in w:
    for a in ('bool b = !(s->f & 0x20); t->a = b + 1;','t->a = !(s->f & 0x20) + 1;'):
     for ty in ('int','u8'):
      try: os.remove(os.environ['S']+'/hc_00affbfc.json')
      except OSError: pass
      sq2=[x.strip()+';' for x in mz5sq.replace('t->a = ((s->f & 0x20) == 0) + 1; ','').replace('t->c = fn_00b7798c(s->f & 0x9f); ','').rstrip(';').split(';')]
      hc('00affbfc','._Z1fP2TfPK2Sfj',SA+CF+'void f(Tf* t, const Sf* s, u32 o) { @@ }',['t->b = 0;',ty+' k = fn_00b7798c(s->f & 0x9f);',a,'t->c = k;']+[x for x in sq2 if 't->b' not in x],14,constraint=lambda o:o.index(ty+' k = fn_00b7798c(s->f & 0x9f);')<o.index('t->c = k;'))
