import lc8; from lc8 import *
F.clear()
W0='#include "wkc2.h"\n'
TY='struct Vl { int v[3]; };\nstruct En { char c0[16]; int k; char c20[16]; Vl v; Vl* as(int q) { return k == q ? &v : 0; } };\nstruct Ls { int z; u32 n; En* d; En* at(u32 i) { return i < n ? &d[i] : 0; } };\nstruct Rg { u16 a, id; Ls l; int pad[6]; };\nstruct Rt { char h[776]; Rg r[128]; Rg* get(u32 h2) { Rg* g = 0; if (h2 <= 127) g = &r[h2]; return g; } };\n'
HD={'a':'u32 h = id >> 16; Rg* g = 0; if (h <= 127) g = &t->r[h]; if (!g || g->id != (u16)id) __asm__ volatile ("tw 31,1,1"); ',
'b':'u16 h = id >> 16; Rg* g = 0; if (h <= 127) g = &t->r[h]; if (g->id != (u16)id) __asm__ volatile ("tw 31,1,1"); ',
'c':'u32 h = id >> 16; Rg* g = 0; if (h <= 127) g = &t->r[h]; if (g->id != (u16)id) __asm__ volatile ("tw 31,1,1"); ',
'd':'u16 h = id >> 16; Rg* g = 0; if (h < 128) g = &t->r[h]; if ((int)g->id != (int)(u16)id) __asm__ volatile ("tw 31,1,1"); ',
'e':'Rg* g = t->get((u16)(id >> 16)); if (g->id != (u16)id) __asm__ volatile ("tw 31,1,1"); '}
GL={'a':'Ls* l = &g->l; ','b':'Ls* l = (Ls*)((u32)g + 4); '}
BD={'a':'if (l->n > i) { En* e = &l->d[i]; Vl* v = &e->v; if (e && e->k == @) return v; return 0; } return 0;',
'b':'En* e; if (i >= l->n) return 0; e = &l->d[i]; Vl* v = &e->v; if (!e || e->k != @) v = 0; return v;',
'c':'if (i >= l->n) return 0; En* e = &l->d[i]; return e && e->k == @ ? &e->v : 0;',
'd':'if (i >= l->n) return 0; En* e = &l->d[i]; return cs(e);',
'e':'En* e = 0; if (i < l->n) e = &l->d[i]; else return 0; Vl* v = &e->v; return (e && e->k == @) ? v : 0;',
'f':'if (i < l->n) { return cs(&l->d[i]); } return 0;',
'g':'if (i >= l->n) return 0; return cs((En*)((char*)l->d + i * 48));'}
CS='static inline Vl* cs(En* e) { if (!e) return 0; switch (e->k) { case @: return &e->v; } return 0; }\n'
CS2='static inline Vl* cs(En* e) { Vl* v = &e->v; if (e && e->k == @) return v; return 0; }\n'
for n,a in enumerate(('00b26708','00b2679c','00b26830','00b268c4')):
  for h in HD:
    for g in GL:
      for b in BD:
        for c,cs in (('1',CS),('2',CS2)):
          if c=='2' and 'cs(' not in BD[b]: continue
          A_(a,h+g+b+c,W0+TY+cs.replace('@',str(n))+'struct Hd { Rt* t; Vl* f(u32 id, u32 i); };\nVl* Hd::f(u32 id, u32 i) { '+HD[h]+GL[g]+BD[b].replace('@',str(n))+' }\n// as ._ZN2Hd1fEjj %s\n'%a)
if __name__=='__main__': main()
