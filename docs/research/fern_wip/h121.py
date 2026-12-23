from h69 import *
W='#include "wkc2.h"\n'
T={}
# find with default: r11 pointer walks (list + 16*i), first test on list itself
FI=['for (int i = 0; i < n; i++) { if (AT(i)->key == k) return AT(i); } return AT(def);',
'for (int i = 0; i < n; i++) { E* e = AT(i); if (e->key == k) return e; } return AT(def);',
'for (int i = 0; i < n; i++) { E* e = AT(i); if (k == e->key) return e; } return AT(def);',
'for (int i = 0; i < n; i++) { if (k == AT(i)->key) return AT(i); } return AT(def);',
'E* e; for (int i = 0; i < n; i++) { e = AT(i); if (k == e->key) goto out; } e = AT(def); out: return e;',
'E* e; for (int i = 0; i < n; i++) { e = AT(i); if (k == e->key) return e; } e = AT(def); return e;']
ATS=['(&list[X])','(list + X)','((E*)((u32)list + (X) * 16))','((E*)((X) * 16 + (u32)list))','((E*)((char*)list + (X) * 16))','at(X)','atu(X)','ati(X)']
for (i,f),(j,at),rt,bn in itertools.product(enumerate(FI),enumerate(ATS),('E*','E&','u32'),('int','u32')):
  body=re.sub(r'AT\((\w+)\)',lambda m:at.replace('X',m[1]),f)
  if rt=='E&': body=re.sub(r'return (\(?[^;]+);',lambda m:'return *'+m[1]+';',body)
  if rt=='u32': body=re.sub(r'return ([^;]+);',lambda m:'return (u32)'+m[1]+';',body)
  use={'E*':'E* e = g.find(fn_00aacba8()); return e->tab[e->idx].v;','E&':'E& e = g.find(fn_00aacba8()); return e.tab[e.idx].v;','u32':'E* e = (E*)g.find(fn_00aacba8()); return e->tab[e->idx].v;'}[rt]
  T[f'{i}{j}{rt[-1]}{bn[0]}']=W+'struct R { char p[4]; int v; char q[308]; }; struct E { int key; R* tab; u32 x; int idx; };\nstruct S { u32 z; E* list; '+bn+' n; int def; inline E* at(int i) { return &list[i]; } inline E* atu(u32 i) { return &list[i]; } inline E* ati(int i) { return (E*)((int)list + i * 16); } inline '+rt+' find(int k) { '+body.replace('int i = 0',bn+' i = 0')+' } };\nextern S g;\nextern "C" { int fn_00aacba8(); int fn_00aa9e88() { '+use+' } }\n'
sv(0xaa9e88,T,12)
