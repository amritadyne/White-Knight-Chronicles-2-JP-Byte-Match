from h69 import *
W='#include "wkc2.h"\n'
T={}
FI=['for (int i = 0; i < n; i++) { if (list[i].key == k) return &list[i]; } return &list[def];',
'for (int i = 0; i < n; i++) { if (k == list[i].key) return &list[i]; } return &list[def];',
'for (int i = 0; i < n; i++) { E* e = &list[i]; if (e->key == k) return e; } return &list[def];',
'for (int i = 0; i < n; i++) { E* e = &list[i]; if (k == e->key) return e; } return &list[def];',
'E* e = list; for (int i = 0; i < n; i++, e++) { if (k == e->key) return e; } return &list[def];',
'for (int i = 0; i < n; i++) { E& e = list[i]; if (e.key == k) return &e; } return &list[def];']
for (i,f),(j,u),(g,gd) in itertools.product(enumerate(FI),enumerate(['E* e = G->find(fn_00aacba8()); return e->tab[e->idx].v;','int k = fn_00aacba8(); E* e = G->find(k); return e->tab[e->idx].v;','return G->find(fn_00aacba8())->cur()->v;','return G->find(fn_00aacba8())->cur2().v;']),enumerate(['extern S g;','extern S* g;'])):
  T[f'{i}{j}{g}']=W+'struct R { char p[4]; int v; char q[308]; }; struct E { int key; R* tab; u32 x; int idx; inline R* cur() { return &tab[idx]; } inline R& cur2() { return tab[idx]; } };\nstruct S { u32 z; E* list; int n; int def; inline E* find(int k) { '+f+' } };\n'+gd+'\nextern "C" { int fn_00aacba8(); int fn_00aa9e88() { '+u.replace('G->','g.' if g==0 else 'g->')+' } }\n'
sv(0xaa9e88,T,5)
T={}
for (i,b),(j,cd),(k,cp) in itertools.product(enumerate(['C c = {0,0,0,1.0f}; B& r = g->list[i].col; c.x = r.r / 255.0f; c.y = r.g / 255.0f; c.z = r.b / 255.0f; Z','C c = {0,0,0,1.0f}; B* r = &g->list[i].col; c.x = r->r / 255.0f; c.y = r->g / 255.0f; c.z = r->b / 255.0f; Z','B* r = &g->list[i].col; C c = {r->r / 255.0f, r->g / 255.0f, r->b / 255.0f, 1.0f}; Z','B* r = &g->list[i].col; C c; __builtin_memset(&c, 0, 16); c.w = 1.0f; c.x = r->r / 255.0f; c.y = r->g / 255.0f; c.z = r->b / 255.0f; Z','Z2']),enumerate(['','inline C conv(B* r) { C c = {0,0,0,1.0f}; c.x = r->r / 255.0f; c.y = r->g / 255.0f; c.z = r->b / 255.0f; return c; }','inline C conv(B* r) { C c = {r->r / 255.0f, r->g / 255.0f, r->b / 255.0f, 1.0f}; return c; }','inline C conv(B* r) { C c = {}; c.w = 1.0f; c.x = r->r / 255.0f; c.y = r->g / 255.0f; c.z = r->b / 255.0f; return c; }']),enumerate(['g->o->col = c;','C* d = &g->o->col; *d = c;','__builtin_memcpy(&g->o->col, &c, 16);'])):
  if (i==4)!=(j>0): continue
  bb=b.replace('Z2',cp.replace('= c;','= conv(&g->list[i].col);') if 'mem' not in cp else 'C c = conv(&g->list[i].col); '+cp).replace('Z',cp)
  for q,gd in enumerate(['if (g->list) { int i = fn_0003f9e4(v); X return 1; } return 0;','int r_ = 0; if (g->list) { int i = fn_0003f9e4(v); X r_ = 1; } return r_;','if (!g->list) return 0; int i = fn_0003f9e4(v); X return 1;']):
   for gl in (0,1):
    t=W+'struct C { float x, y, z, w; }; struct B { u8 r, g, b, a; }; struct R { char p[48]; B col; char q[4]; }; struct O { char p[108]; C col; }; struct G { char p[24]; O* o; R* list; }; '+cd+['extern G g;','extern G* g;'][gl]+'\nextern "C" { int fn_0003f9e4(void*); int fn_001bd130(void* v) { '+gd.replace('X',bb)+' } }\n'
    T[f'{i}{j}{k}{q}{gl}']=t if gl else t.replace('g->','g.')
sv(0x1bd130,T,6)
