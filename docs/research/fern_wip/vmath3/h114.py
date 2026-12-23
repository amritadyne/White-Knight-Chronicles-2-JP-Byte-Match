from h69 import *
W='#include "wkc2.h"\nstruct Q;\n'
T={}
P1=['R* p = &GG->list[lo]; for (int i = lo + 1; i <= hi; i++) { R* q = p + 1; C(p, q) p = q; }',
'R* p = &GG->list[lo]; for (int i = lo; i < hi; i++) { R* q = p + 1; C(p, q) p = q; }',
'R* p = &GG->list[lo]; R* q = p + 1; for (int i = lo + 1; i <= hi; i++) { C(p, q) p = q; q++; }',
'R* p = &GG->list[lo]; for (int i = lo + 1; i <= hi; i++) { R* q = p + 1; C(p, q) p++; }',
'R* a = GG->list; R* p = &a[lo]; for (int i = lo + 1; i <= hi; i++) { R* q = &a[i]; C(p, q) p = q; }']
P2=['R* p = &GG->list[hi]; for (int j = hi - 1; j >= lo; j--) { R* q = p - 1; C(q, p) p = q; }',
'R* p = &GG->list[hi]; for (int j = hi; j > lo; j--) { R* q = p - 1; C(q, p) p = q; }',
'R* p = &GG->list[hi]; R* q = p - 1; for (int j = hi - 1; j >= lo; j--) { C(q, p) p = q; q--; }',
'R* p = &GG->list[hi]; for (int j = hi - 1; j >= lo; j--) { R* q = p - 1; C(q, p) p--; }',
'R* a = GG->list; R* p = &a[hi]; for (int j = hi - 1; j >= lo; j--) { R* q = &a[j]; C(q, p) p = q; }']
import re
for (a,p1),(b,p2),cn,sw,st in itertools.product(enumerate(P1),enumerate(P2),(0,1),('swp(X, Y);','R t; __builtin_memcpy(&t, X, 16); __builtin_memcpy(X, Y, 16); __builtin_memcpy(Y, &t, 16);'),('u32 c, d;','u32 c[2];')):
  if a!=b and (a>1 or b>1): continue
  def sub(p): return '{ '+re.sub(r'C\((\w), (\w)\)',lambda m:'if ('+['X->key >= Y->key','Y->key <= X->key'][cn].replace('X',m[1]).replace('Y',m[2])+') { '+sw.replace('X',m[1]).replace('Y',m[2])+' sw = true; }',p)+' }'
  T[f'{a}{b}{cn}{sw[0]}{st}']=(W+'struct R { u32 a; u32 key; '+st+' };\nstatic inline void swp(R* x, R* y) { R t; __builtin_memcpy(&t, x, sizeof(R)); __builtin_memcpy(x, y, sizeof(R)); __builtin_memcpy(y, &t, sizeof(R)); }\nstruct G { char p[216]; Q* ok; u32 q; int n; R* list; };\nextern G* M;\nextern "C" int fn_00473158() { if (!GG->ok) return 0; if (!GG->list) return 0; if (!GG->n) return 0; int lo = 0; int hi = GG->n - 1; bool sw; do { sw = false; '+sub(p1)+' if (!sw) break; hi--; sw = false; '+sub(p2)+' lo++; } while (sw); return 1; }\n').replace('GG','M')
sv(0x473158,T,6)
