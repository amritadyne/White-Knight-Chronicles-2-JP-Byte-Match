from h69 import *
W='#include "wkc2.h"\nstruct Q;\n'
T={}
P1=['for (int i = lo + 1; i <= hi; i++) { SW(A(i - 1), A(i)) }','for (int i = lo; i < hi; i++) { SW(A(i), A(i + 1)) }','for (int i = lo; i + 1 <= hi; i++) { SW(A(i), A(i + 1)) }','for (int i = lo; i <= hi - 1; i++) { SW(A(i), A(i + 1)) }']
P2=['for (int j = hi - 1; j >= lo; j--) { SW(A(j), A(j + 1)) }','for (int j = hi; j > lo; j--) { SW(A(j - 1), A(j)) }','for (int j = hi; j - 1 >= lo; j--) { SW(A(j - 1), A(j)) }','for (int j = hi; j >= lo + 1; j--) { SW(A(j - 1), A(j)) }']
import re
for (a,p1),(b,p2),(c,sw),(d,out),(e,acc),st in itertools.product(enumerate(P1),enumerate(P2),enumerate(['if (x.key >= y.key) { R t = x; x = y; y = t; sw = true; }','if (x->key >= y->key) { R t = *x; *x = *y; *y = t; sw = true; }']),enumerate(['bool sw; do { sw = false; P1 if (!sw) break; hi--; sw = false; P2 lo++; } while (sw);','for (;;) { bool sw = false; P1 if (!sw) break; hi--; sw = false; P2 if (!sw) break; lo++; }']),enumerate(['M->list[I]','a[I]']),('u32 c[2];','char c[8];')):
  def sub(p):
    q=re.sub(r'SW\(A\((.*?)\), A\((.*?)\)\) \}',lambda m:('R& x = %s; R& y = %s; ' if c==0 else 'R* x = &%s; R* y = &%s; ')%(acc.replace('I',m[1]),acc.replace('I',m[2]))+sw+' }',p)
    return '{ R* a = M->list; '+q+' }' if e==1 else q
  o=out.replace('P1',sub(p1)).replace('P2',sub(p2))
  T[f'{a}{b}{c}{d}{e}{st[0]}']=W+'struct R { u32 a; u32 key; '+st+' };\nstruct G { char p[216]; Q* ok; u32 q; int n; R* list; };\nextern G* M;\nextern "C" int fn_00473158() { if (!M->ok) return 0; if (!M->list) return 0; if (!M->n) return 0; int lo = 0; int hi = M->n - 1; '+o+' return 1; }\n'
r=sorted(E3(0x473158,T)); print(len(r),[x[2][-300:] for x in r if x[0]>1e8][:1])
print([(x[0],x[1]) for x in r[:16]])
sv(0x473158,T,1)
print([(x[0],x[1]) for x in r if x[1][4]=='1'][:12])
x=[x for x in r if x[1][4]=='1'][0]; open('build/try/ke/s1.cpp','w').write(T[x[1]])
