import e4; from e4 import *
o4={k:v for k,v in F['00b1e78c']}; z=o4['s6_0']; F.clear()
G2=dict(G)
OA='Op((Rx*)y)'
G2.update({'a':lambda t:t.replace('fn_00c6eb6c(&o->a20, Op((Rx*)y));','{ void* q = &o->a20; fn_00c6eb6c(q, Op((Rx*)y)); }'),
'b':lambda t:t.replace('o->bd.cp(y->bd);','{ Bd* z = &o->bd; z->a = y->bd.a; z->b = y->bd.b; }'),
'c':lambda t:t.replace(C4,'void cp(const Bd& o) { a.q = o.a.q; b.q = o.b.q; }'),
'd':lambda t:t.replace(C4,'void cp(const Bd& o) { a = o.a; __builtin_altivec_stvx(%so.b.q, 16, (void*)this); }'%VI),
'e':lambda t:t.replace(C4,'void cp(const Bd& o) { cp2(o.a, o.b); } void cp2(const Vx& x, const Vx& y) { a = x; b = y; }'),
'f':lambda t:t.replace(OPB,'Bd() { b.z2(); a.z2(); }'),
'g':lambda t:t.replace(OPB,'Bd() { Vx k; k.z2(); a = k; b = k; }'),
'h':lambda t:t.replace(OPB,'Bd() : a(), b() { cl(); } void cl() { a.z2(); b.z2(); }'),
'i':lambda t:t.replace(OPB,'Bd() { a.z2(); b = a; }'),
'j':lambda t:t.replace('fn_00b0b198(y); o->bd.cp(y->bd);','fn_00b0b198(y); o->sb(y->bd);').replace('{ bd = z; }','{ bd.cp(z); }'),
'k':lambda t:t.replace('Ar<Rx*> a20; Bd bd;','struct Az { Ar<Rx*> a; } a20; Bd bd;'),
'l':lambda t:t.replace('fn_00c6eb6c(&o->a20,','fn_00c6eb6c(&o->a20.cap,'),
'm':lambda t:t.replace('fn_00c6eb6c(&o->a20,','fn_00c6eb6c((char*)o + 20,'),
'n':lambda t:t.replace('Vx a, b; Bd() ','Vx a; Vx b; Bd() ').replace('struct Bd {','struct __attribute__((aligned(16))) Bd {')})
ks=list(G2)
for k in ks:
  for e in ('Rx*','Op'):
    A_('00b1e78c',k+e,G2[k](z).replace('Ar<Rx*> a20','Ar<%s> a20'%e))
for a,b in (('5','b'),('5','j'),('a','j'),('5','3'),('5','e'),('5','6'),('a','b'),('5','i'),('j','i')): A_('00b1e78c',a+b,G2[a](G2[b](z)))
if __name__=='__main__': main()
