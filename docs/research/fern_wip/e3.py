import e2; from e2 import *
o=dict(F['00b1e78c']); F.clear()
OPB='Bd() { a.z2(); b.z2(); }'
C4='void cp(const Bd& o) { a = o.a; b = o.b; }'
import re
G={'0':lambda t:t,
'1':lambda t:t.replace(C4,'Bd& operator=(const Bd& o) { a = o.a; b = o.b; return *this; }').replace('o->bd.cp(y->bd)','o->bd = y->bd'),
'2':lambda t:t.replace(C4,'Bd(const Bd& o) { a = o.a; b = o.b; } '+C4),
'3':lambda t:t.replace('o->bd.cp(y->bd)','o->sbb(y->gb())').replace('Bd bd; void sb(','Bd bd; void sbb(const Bd& z) { bd.cp(z); } void sb(').replace('Bd bd; Yb()','Bd bd; const Bd& gb() const { return bd; } Yb()'),
'4':lambda t:t.replace('o->bd.cp(y->bd);','{ Bd& z = o->bd; z.cp(y->bd); }'),
'5':lambda t:t.replace('fn_00c6eb6c(&o->a20, Op((Rx*)y));','o->ad(y);').replace('Bd bd; void sb(','Bd bd; void ad(void* y) { fn_00c6eb6c(&a20, Op((Rx*)y)); } void sb('),
'6':lambda t:t.replace('Ob(u32 i) { f16 = i; }','Ob(u32 i) : f16(i) {}'),
'7':lambda t:t.replace('Ob(u32 i) { f16 = i; }','Ob() {}').replace('new Ob(i);','new Ob; o->f16 = i;'),
'8':lambda t:t.replace('Bd(const Bd','Bd(const Bd').replace(C4,C4.replace('a = o.a; b = o.b;','b = o.b; a = o.a;')),
'9':lambda t:t.replace('o->b.asg(m->d->v[i]->nm);','o->b.asg(m->nm(i));').replace('struct Mz { char x[28]; D2* d; };','struct Mz { char x[28]; D2* d; const char* nm(u32 i) const { return d->v[i]->nm; } };')}
for n in ('aca14','aba14','aca04'):
  for k,g in G.items():
    for e in ('Rx*','Op','int'):
      A_('00b1e78c',n+k+e,g(o[n]).replace('Ar<Rx*> a20','Ar<%s> a20'%e))
if __name__=='__main__': main()
