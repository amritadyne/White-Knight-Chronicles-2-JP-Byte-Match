import os
import sys,re
import mz5; from mz5 import *
F.clear()
from mam import main
from hc import hc
P=[]
for l8 in ('for (u32 i = 0; i < n; i++, x++, y++) if (*x != *y) return false;','for (; n; n--, x++, y++) if (*x != *y) return false;','for (u32 i = 0; i < n; ++i, ++x, ++y) { if (*y != *x) return false; }','u32 i = 0; while (i < n) { if (*x != *y) return false; ++x; ++y; ++i; }'):
 for ty in ('u64','long long'):
  for sw in (0,1):
   for by in ('const u8* x = (const u8*)a->p + m * 8; const u8* y = (const u8*)b->p + m * 8;','const u8* y = (const u8*)b->p + m * 8; const u8* x = (const u8*)a->p + m * 8;'):
    e='static inline bool e8(const u8* x, const u8* y, u32 n) { %s return true; }\nstatic inline bool e64(const %s* x, const %s* y, u32 n) { %s return true; }\n'%(l8,ty,ty,l8)
    for sx in (0,1):
     e2=e+'static inline bool eq(const Ky* a, const Ky* b) { if (a->n != b->n) return false; u32 r = a->n & 7; u32 m = a->n >> 3; %s return e8(%s, r) && e64((const %s*)%s->p, (const %s*)%s->p, m); }\n'%(by,'x, y' if sx==0 else 'y, x',ty,'ab'[sw],ty,'ba'[sw])
     for u in ('eq(k, &n->k)',):
      P.append(SA+KY+e2+'N* f(N* n, const Ky* k) { return %s ? n : 0; }'%u)
C('00b691ec','P1NPK2Ky',*P)
P=[]
import itertools as it
T1=['k * 4 + (al(n * 2) + (n * 16 + 32))','k * 4 + (n * 16 + al(n * 2) + 32)','k * 4 + n * 16 + al(n * 2) + 32','al(n * 2) + n * 16 + 32 + k * 4','n * 16 + al(n * 2) + 32 + k * 4']
for t in T1:
 for a in ('s += al(%s); return al(s);','return al(s + al(%s));','u32 q = %s; return al(s + al(q));','u32 q = %s; q = al(q); return al(s + q);','return al(al(%s) + s);'):
  for d in ('u32 s = al(fn_00b5da5c(o, &a) + 80); n = 32; u32 k = fn_00b5df7c(o, x, 25, y, &n);','n = 32; u32 s = al(fn_00b5da5c(o, &a) + 80); u32 k = fn_00b5df7c(o, x, 25, y, &n);','n = 32; u32 s = al(fn_00b5da5c(o, &a) + 80); u32 k = fn_00b5df7c(o, x, 25, y, &n) * 4;','n = 32; u32 s = fn_00b5da5c(o, &a) + 80; u32 k = fn_00b5df7c(o, x, 25, y, &n); s = al(s);'):
   e=d+' '+a%t
   if '* 4;' in d: e=e.replace('k * 4','k')
   P.append(SA+AL+'u32 f(void* o) { u32 a; u32 n; u32 x[25]; u32 y[32][2]; fn_00bce070(o); %s }'%e)
C('00b5eab8','Pv',*P)
P=[]
for sz in ('u32 t = al(s.b * 4) + (s.b * 48 + s.c * 32); t += s.d * 16; t += s.c * 16;','u32 t = s.b * 48 + s.c * 32; t += al(s.b * 4); t += s.d * 16; t += s.c * 16;','u32 t = s.b * 48; t += s.c * 32; t += al(s.b * 4); t += s.d * 16; t += s.c * 16;','u32 t = al(s.b * 4); t += s.b * 48 + s.c * 32; t += s.d * 16; t += s.c * 16;','u32 t = al(s.b * 4) + (s.b * 48 + s.c * 32); t += s.d * 16; t = s.c * 16 + t;','u32 h = s.b * 48 + s.c * 32; u32 t = al(s.b * 4) + h; t += s.d * 16; t += s.c * 16;','u32 h = s.b * 48; h += s.c * 32; h = al(s.b * 4) + h; h = h + s.d * 16; u32 t = s.c * 16; t += h;'):
 for z in ('al(t)','(t + 15) & ~15','t & ~15'):
  P.append(SA+E1+E2%'inline Sz() { a = b = c = d = 0; }'+'Bk* f(void* o) { Sz s; fn_00aea3a0(o, &s); s.c++; %s Bk* p = new Bk(%s, s.a); fn_00af35d8(p, o, 0); fn_00b6b9e4(p); return p; }'%(sz,z))
C('00af37ec','Pv',*P)
if __name__=='__main__':
  w=sys.argv[1:]
  if not w or w[0][0]=='0': main()
  if 'a' in w: hc('00b82e10','._Z1fP2Vx',SA+flds+'void f(Vx* p) { @@ }',[x.strip()+';' for x in 'p->x = 0; p->y = 0; p->w = 4096; p->h = 4096; p->n = 0.0f; p->f = 1.0f; p->o0 = 2048.0f; p->o1 = 2048.0f; p->o2 = 0.0f; p->o3 = 1.0f; p->s0 = 2048.0f; p->s1 = 2048.0f; p->s2 = 0.0f; p->s3 = 1.0f; p->sx = 0; p->sy = 0; p->sw = 4096; p->sh = 4096; p->c0 = 0; p->c1 = 0xffffff00; p->c2 = 0; p->c3 = 0; p->c4 = 0; p->c5 = 0'.split(';')],25)
  if 'b' in w:
    for a in ('bool b = !(s->f & 0x20); t->a = b + 1;','t->a = (s->f & 0x20) ? 1 : 2;','int b = (s->f & 0x20) == 0; t->a = b + 1;'):
      try: os.remove(os.environ['S']+'/hc_00affbfc.json')
      except OSError: pass
      sq2=[x.strip()+';' for x in sq.replace('t->a = ((s->f & 0x20) == 0) + 1; ','').replace('t->c = fn_00b7798c(s->f & 0x9f); ','').rstrip(';').split(';')]
      hc('00affbfc','._Z1fP2TfPK2Sfj',SA+CF+'void f(Tf* t, const Sf* s, u32 o) { @@ }',['t->c = fn_00b7798c(s->f & 0x9f);',a]+sq2,12)
