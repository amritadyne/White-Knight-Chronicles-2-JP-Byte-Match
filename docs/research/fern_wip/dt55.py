from dt43 import *
if __name__=='__main__':
  X=X0%12
  Q9=HKQ(352,49,'Q(void*, void*, u32) __asm__("fn_00bc3ca0");')
  import itertools
  for ex in (Q9,Q9.replace('extern __thread tlsr tls_00bdd1b0_0;','static __thread tlsr tls_00bdd1b0_0;')):
   for sg in ('extern int S_g[];',):
    for u in ('u32 k = (t->c << 16) | t->a; o->t = t; t->q = new Q(o, S_g, k);','o->t = t; t->q = new Q(o, S_g, (t->c << 16) | t->a);','o->t = t; Q* q = new Q(o, S_g, (t->c << 16) | t->a); t->q = q;'):
     for g in ('if (t->q) return; if (t->f) return; ','if (t->q || t->f) return; ','if (!t->q && !t->f) { '):
      D('000986dc',R+ex+sg+'\nstruct T; struct O { int a, b; T* t; };\nstruct T { u32 a; int b; u32 c; char p[20]; Q* q; char w[68]; u8 e, f; };\nextern "C" void fn_000986dc(T* t, O* o) { '+g+u+' t->e = 1; '+('} ' if '{' in g else '')+'}\n','.fn_000986dc')
