from fl import *
import re
Q=open('/home/user/land/src/game/sg_00a4b1fc.cpp').read().replace('_00a4b1fc',''); i=Q.index('u32 f(u32 h'); H=Q[:i]
V=[]
for w in ('int w = w_v','u16 w = w_v','u32 w = w_v'):
 pass
for sg in ('u32 h, int s, int u, const void* q, int k','u32 h, u16 s, u8 u, const void* q, int k','u32 h, u32 s, u32 u, const void* q, u32 k','u32 h, int s, u32 u, const void* q, int k'):
 for g in ('if (k != 4 && k != 5 && k != 6) return 52000;','if (k < 4 || k > 6) return 52000;'):
  for t in ('m.a = q; m.b = (u8)u; m.c = b; m.d = n; m.tot = (u8)u; m.tot += n; m.cnt = 2;','m.a = q; m.b = u & 255; m.c = b; m.d = n; m.tot = m.b + m.d; m.cnt = 2;','m.c = b; m.a = q; m.b = (u8)u; m.d = n; m.cnt = 2; m.tot = m.b + m.d;'):
   for B in ('u8 b[4]; Ms m;','Ms m; u8 b[4];','u8 b[3]; Ms m;'):
    for r0 in ('u32 r = 2;',):
     V.append(H+'u32 f(%s) { %s u32 er = stub_00a4a400(); if (er) return er; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { %s int n; fn_00a40114(b, k); if (s) { fn_00a40114(b + 1, u | 128); fn_00a401b4(b + 2, s); n = 4; } else { fn_00a40114(b + 1, u); n = 2; } %s r = c->m_152(c->m_120, 47, 0xffff, &m, 64); } } stub_00a4a448(); return r; }\n// as ._Z1f%s 00a4a478\n'%(sg,g,B,t,{'u32 h, int s, int u, const void* q, int k':'jiiPKvi','u32 h, u16 s, u8 u, const void* q, int k':'jthPKvi','u32 h, u32 s, u32 u, const void* q, u32 k':'jjjPKvj','u32 h, int s, u32 u, const void* q, int k':'jijPKvi'}[sg]))
fl('00a4a478',V,900)
H='#include "wkc2.h"\nextern "C" { int fn_00bc8710(const char*); int fn_00bcdd80(const char*, const char*, u32); }\nstruct T { char z[248]; int n; const char* s[8]; u32 l[8]; };\n'
V=[]
for th in ('',' throw()'):
 for rt in ('int','u32'):
  for lp in ('for (int i = 0; i < n; i++)','for (int i = 0; i != n; i++)'):
   for b in ('if (r > t->l[i]) { if (fn_00bcdd80(t->s[i], s + r - t->l[i], t->l[i]) == 0) return r - t->l[i]; }','u32 k = r - t->l[i]; if (r > t->l[i] && !fn_00bcdd80(t->s[i], s + k, t->l[i])) { r = k; break; }','if (r > t->l[i] && !fn_00bcdd80(t->s[i], s + (r - t->l[i]), t->l[i])) { r -= t->l[i]; break; }','u32 m = t->l[i]; if (m < r) { u32 k = r - m; if (!fn_00bcdd80(t->s[i], s + k, m)) return k; }'):
    for n in ('int n = t->n; ',''):
     V.append(H.replace('u32);','u32)%s;'%th).replace('int fn_00bc8710','%s fn_00bc8710'%rt)+'u32 f(T* t, const char* s) { u32 r = fn_00bc8710(s); %s%s { %s } return r; }\n// as ._Z1fP1TPKc 00ac0178\n'%(n,lp if n else lp.replace(' n;',' t->n;'),b))
fl('00ac0178',V,500)
