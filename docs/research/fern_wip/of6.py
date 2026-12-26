import oe9; from oe9 import *
F.clear()
r=re.search(r'static inline bool rm\(.*\n',open('/tmp/claude-0/s/551377546439/scratchpad/keep/b3ea4.cpp').read())[0]
import itertools
LKS='struct Lk { M* m; Lk(M* a) : m(a) { fn_00adfe40(m); } ~Lk() { fn_00adfd88(m); } };\n'
P1=['fn_00ae268c(x); fn_00acf1b0(t)->v1(x, 0x10300003, 0, 0); ','fn_00ae268c(x); t->fin(x, 0x10300003); ','fn_00ae268c(x); Al* al = fn_00acf1b0(t); al->v1(x, 0x10300003, 0, 0); ']
P2='x->w84 = 0; x->t = t; push(&t->fr, x); '
for kk,(p1,cond,rmu,lk,g,wm) in enumerate(itertools.product(P1,range(4),range(6),range(4),range(3),range(1))):
  el=['if (unlikely(x->fl & 0x80)) { A} else { B}','if (likely(!(x->fl & 0x80))) { B} else { A}','if (likely((x->fl & 0x80) == 0)) { B} else { A}','if (x->fl & 0x80) { A} else { B}'][cond].replace('A',p1).replace('B',P2)
  bd=['bool k = rm(&t->l, x); if (likely(k))','bool k = rm(&t->l, x); if (likely(k != 0))','bool k = t->rem(x); if (likely(k))','int k = rm(&t->l, x); if (likely(k))','bool k; k = rm(&t->l, x); if (unlikely(!k)) ; else','if (likely(rm2(&t->l, x)))'][rmu]+' { fn_00acf114(x->q, 0); t->n--; %s }'%el
  bd=['fn_00adfe40(&t->m); %s fn_00adfd88(&t->m);','Lk l_(&t->m); %s','M* m = &t->m; fn_00adfe40(m); %s fn_00adfd88(m);','t->lock(); %s t->unlock();'][lk]%bd
  bd=['if (likely(x != 0)) { %s }','if (unlikely(x == 0)) return; %s','if (!likely(x != 0)) return; %s'][g]%bd
  fx=['x->q','&x->qq'][0]
  C('00ad3ea4','P1TP1X',z+FE+'struct T; struct X { u32 z[2]; T* t; X* nx; u32 z2[8]; u8 q[32]; %s fl; u32 w84; };\n'%['u32','volatile u32'][wm]+M_+LKS+r+'static inline bool rm2(X** h, X* x) { bool k = rm(h, x); return k; }\nstatic inline void push(X** h, X* x) { x->nx = *h; *h = x; }\n'+E1+'struct T;\n'+S1b0+'struct T { u64 z[2]; M m; u32 z2[128]; X* fr; X* l; int n; bool rem(X* x) { return rm(&l, x); } void lock() { fn_00adfe40(&m); } void unlock() { fn_00adfd88(&m); } void fin(X* x, u32 c) { fn_00acf1b0(this)->v1(x, c, 0, 0); } };\n'+'void f(T* t, X* x) { %s }'%bd)

import random; random.seed(1); F['00ad3ea4']=random.sample(F['00ad3ea4'],520)
if __name__=='__main__':
  for a in sys.argv[1:] or F:
    r=par(a,F[a],700); q=sorted([(x[0],int(re.search(r'_(\d+)\.cpp',x[2])[1])) for x in r]); print(q[:10])
