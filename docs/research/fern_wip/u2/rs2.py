from rr3 import *
H='#include "wkc2.h"\nstruct Ent { u32 a, b, c, d; }; struct Gg { void (*fn)(u32, u32); u32 x4; u8 on; Ent* e; u32* c; u32 n, mx; }; extern Gg g_015346b8_;\n'
V=[]
for ck in ('g.on == 1 && g.e != 0 && g.c != 0','g.on == 1 && __builtin_expect(g.e != 0, 1) && __builtin_expect(g.c != 0, 1)'):
 for ix in ('ch * g.mx + a','a + ch * g.mx'):
  for st in ('e->a = p; e->b = q; e->c = x; e->d = y;','e->d = y; e->a = p; e->b = q; e->c = x;'):
   for pc in ('u32* k = &g.c[ch]; if (*k <= g.mx) { if (a >= *k) *k = a + 1;','if (g.c[ch] <= g.mx) { if (g.c[ch] <= a) g.c[ch] = a + 1;'):
    for g in ('Gg& g = g_015346b8_;',''):
     for R,rt in (('u32','u32'),('int','int'),('u64','u64'),('u32','u64')):
      for fm in (0,1):
       if fm==0: b='%s r = 5; if (%s) { r = 2; if (a <= 255 && ch < g.n) { r = 1003; %s r = 1002; Ent* e = &g.e[%s]; if (!e->a) { r = 0; %s if (g.fn) { g.fn(a, ch); r = 0; } } } } } return r & 1007;'%(R,ck,pc,ix,st)
       else: b='%s r; if (!(%s)) r = 5; else if (a > 255 || ch >= g.n) r = 2; else { r = 1003; %s r = 1002; Ent* e = &g.e[%s]; if (!e->a) { r = 0; %s if (g.fn) { g.fn(a, ch); r = 0; } } } } return r & 1007;'%(R,ck,pc,ix,st)
       if not g: b=b.replace('g.','g_015346b8_.').replace('sg_','g_') 
       V.append(H+'%s f(u32 a, u32 ch, u32 p, u32 q, u32 x, u32 y) { %s %s }\n// as ._Z1fjjjjjj 00a41ac4\n'%(rt,g,b))
go2('00a41ac4',V,['-O2'],'u2',1200)
