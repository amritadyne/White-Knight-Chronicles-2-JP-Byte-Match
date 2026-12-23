from h69 import *
W='#include "wkc2.h"\n'
T={}
# list search where address of the element is formed at the top level
FI=['for (int i = 0; i < n; i++) { if (k == list[i].key) return &list[i]; } return &list[def];',
'int i; for (i = 0; i < n; i++) { if (k == list[i].key) return &list[i]; } return &list[def];',
'for (int i = 0; i < n; i++) { if (at(i)->key == k) return at(i); } return at(def);',
'for (int i = 0; i < n; i++) { if (at(i)->is(k)) return at(i); } return at(def);',
'for (int i = 0; i < n; i++) { E* e = at(i); if (e->is(k)) return e; } return at(def);',
'E* r = 0; int i = 0; for (; i < n; i++) { if (at(i)->is(k)) { r = at(i); break; } } if (i >= n) r = at(def); return r;',
'int j = def; for (int i = 0; i < n; i++) { if (at(i)->is(k)) { j = i; break; } } return at(j);']
AT={'p':'inline E* at(int i) { return &list[i]; }','u':'inline E* at(int i) { return (E*)((u32)list + i * 16); }','v':'inline E* at(int i) { return (E*)(i * 16 + (u32)list); }','c':'inline E* at(int i) { return (E*)((char*)list + i * 16); }','x':'inline E* at(u32 i) { return &list[i]; }'}
for (i,f),(ak,at),(j,u),fl in itertools.product(enumerate(FI),AT.items(),enumerate(['E* e = g.find(fn_00aacba8()); return e->tab[e->idx].v;','return g.find(fn_00aacba8())->cur()->v;','int k = fn_00aacba8(); return g.find(k)->cur()->v;']),(0,1)):
  s=W+'struct R { char p[4]; int v; char q[308]; }; struct E { int key; R* tab; u32 x; int idx; inline R* cur() { return &tab[idx]; } inline bool is(int k) const { return '+['key == k','k == key'][fl]+'; } };\nstruct S { u32 z; E* list; int n; int def; '+at+' inline E* find(int k) { '+f+' } };\nextern S g;\nextern "C" { int fn_00aacba8(); int fn_00aa9e88() { '+u+' } }\n'
  T[f'{i}{ak}{j}{fl}']=s
sv(0xaa9e88,T,12)
