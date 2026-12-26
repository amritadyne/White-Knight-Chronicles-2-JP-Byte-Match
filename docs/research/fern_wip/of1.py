import oe9; from oe9 import *
F.clear()
RL=sorted(RS)
G2=['if (unlikely(!fn_00c5f334(t)) || unlikely(!fn_00c5eb70(x))) return; %s','if (unlikely(!fn_00c5f334(t))) return; if (unlikely(!fn_00c5eb70(x))) return; %s']
for r in RL:
 for g in G2[:1]:
  C('00ad7ef0','P1TP1Xyc',z+XT.replace('bool','char')+FE+S21+M_+'struct T { u64 z[7]; M m; u32 z2[108]; X* l; };\n'+r+'void f(T* t, X* x, u64 v, char b) { %s }'%(g%'fn_00adfe40(&t->m); if (rm(&t->l, x)) { x->v = v; x->b = b; fn_00ad2178(t, x); } fn_00adfd88(&t->m);'))
EL='t->n--; if (unlikely(x->fl & 0x80)) { fn_00ae268c(x); fn_00acf1b0(t)->v1(x, 0x10300003, 0, 0); } else { x->w84 = 0; x->t = t; x->nx = t->fr; t->fr = x; }'
for r in RL:
 for w in range(3):
  r2=[r,re.sub(r'if \((unlikely\(\w == 0\)|!likely\(\w != 0\)|\w == 0)\) return false; ','',r,count=1),r][w]
  bd='fn_00adfe40(&t->m); if (likely(rm(&t->l, x))) { fn_00acf114(x->q, 0); %s } fn_00adfd88(&t->m);'%EL
  g=['if (unlikely(x == 0)) return; %s','if (unlikely(x == 0)) return; %s','if (unlikely(x == 0)) return; %s'][w]
  if w==2: bd=bd.replace('if (likely(rm(&t->l, x)))','bool k = rm(&t->l, x); if (likely(k))')
  C('00ad3ea4','P1TP1X',z+FE+'struct T; struct X { u32 z[2]; T* t; X* nx; u32 z2[8]; u8 q[32]; u32 fl; u32 w84; };\n'+M_+r2+'struct T { u64 z[2]; M m; u32 z2[128]; X* fr; X* l; int n; };\n'+E1+S1b0+'void f(T* t, X* x) { %s }'%(g%bd))
import random; random.seed(3); F['00ad3ea4']=random.sample(F['00ad3ea4'],600)
if __name__=='__main__':
  for a in sys.argv[1:] or F:
    r=par(a,F[a],700); q=sorted([(x[0],int(re.search(r'_(\d+)\.cpp',x[2])[1])) for x in r]); print(q[:10])
