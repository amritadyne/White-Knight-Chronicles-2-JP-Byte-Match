from h69 import *
T={}
HD='#include "wkc2.h"\nstruct R { u32 a; u32 key; char c[84]; };\nstruct G { char p[244]; R* list; u32 z; int n; };\nextern G* M;\n'
SW={'m':'R t; __builtin_memcpy(&t, X, sizeof(R)); __builtin_memcpy(X, Y, sizeof(R)); __builtin_memcpy(Y, &t, sizeof(R));','a':'R t = *X; *X = *Y; *Y = t;'}
UP=['ST; for (int i = lo + 1; i <= hi; i++) { if (p->key >= q->key) { SW(p, q) sw = true; } p = q; q++; } return sw;','ST; for (int i = lo; i < hi; i++) { if (p->key >= q->key) { SW(p, q) sw = true; } p = q; q++; } return sw;']
DN=['ST; for (int j = hi - 1; j >= lo; j--) { if (q->key >= p->key) { SW(q, p) sw = true; } p = q; q--; } return sw;','ST; for (int j = hi; j > lo; j--) { if (q->key >= p->key) { SW(q, p) sw = true; } p = q; q--; } return sw;','ST; for (int j = hi - 1; lo <= j; j--) { if (q->key >= p->key) { SW(q, p) sw = true; } p = q; q--; } return sw;']
OUT=['for (;;) { if (!up(L lo, hi)) break; hi--; if (!down(L lo, hi)) break; lo++; }','bool sw; do { sw = up(L lo, hi); if (!sw) break; hi--; sw = down(L lo, hi); lo++; } while (sw);','while (up(L lo, hi)) { hi--; if (!down(L lo, hi)) break; lo++; }','while (up(L lo, hi)) { if (!down(L lo, --hi)) break; lo++; }']
import re
for (a,u),(b,d),(c,o),(sk,sw),lp,ord_,bt in itertools.product(enumerate(UP),enumerate(DN),enumerate(OUT),SW.items(),(0,1,2),(0,1),('bool','u8')):
  if a==1 and b!=1: continue
  if a==0 and b==1: continue
  def fix(x,idx,sg):
    st=f'bool sw = false; R* p = &LIST[{idx}]; R* q = p {sg} 1' if ord_==0 else f'R* p = &LIST[{idx}]; R* q = p {sg} 1; bool sw = false'
    x=x.replace('ST',st).replace('LIST',['M->list','list','l'][lp]).replace('bool',bt)
    x=re.sub(r'SW\((\w), (\w)\)',lambda m:sw.replace('X',m[1]).replace('Y',m[2]),x)
    return ('R* l = M->list; ' if lp==2 else '')+x
  par='R* list, int lo, int hi' if lp==1 else 'int lo, int hi'
  T[f'{a}{b}{c}{sk}{lp}{ord_}{bt[0]}']=HD+f'static inline {bt} up({par}) {{ '+fix(u,'lo','+')+f' }}\nstatic inline {bt} down({par}) {{ '+fix(d,'hi','-')+' }\nextern "C" { static __attribute__((noinline)) bool stub_0045e48c(G* m) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(m)); return r; }\nint fn_00462968() { G* m = M; if (!stub_0045e48c(m)) return 0; int lo = 0; int hi = m->n - 1; '+o.replace('L ','M->list, ' if lp==1 else '')+' return 1; } }\n'
sv(0x462968,T,8)
