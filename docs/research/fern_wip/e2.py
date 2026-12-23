import e1; from e1 import *
o=dict(F['00b1e78c']); F.clear()
W0='{ Op w((Rx*)y); fn_00c6eb6c(&o->a20, w); }'
WW={'0':W0,'1':'fn_00c6eb6c(&o->a20, Op((Rx*)y));'}
BC={'0':'o->bd = y->bd;','1':'o->bd.a = y->bd.a; o->bd.b = y->bd.b;','2':'o->sb(y->bd);','3':'o->bd.a.q = y->bd.a.q; o->bd.b.q = y->bd.b.q;','4':'o->bd.cp(y->bd);'}
for n in ('aca','aaa','aba','ada'):
  for w,wv in WW.items():
    for b,bv in BC.items():
      t=o[n]; assert W0 in t
      t=t.replace(W0,wv).replace('o->bd = y->bd;',bv).replace('Bd bd; Ob(u32 i)','Bd bd; void sb(const Bd& z) { bd = z; } Ob(u32 i)').replace('Bd() { a.z2(); b.z2(); }','Bd() { a.z2(); b.z2(); } void cp(const Bd& o) { a = o.a; b = o.b; }')
      A_('00b1e78c',n+w+b,t)
if __name__=='__main__': main()
