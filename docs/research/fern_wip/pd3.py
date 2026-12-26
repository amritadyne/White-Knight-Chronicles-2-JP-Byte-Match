import pd2,itertools
from pd2 import *
O=dict(F); F.clear()
a='00ae07d8'; F[a]=[re.sub(r'(80012001\)) (fn_00adea8c\("FIOS: cellSysmoduleInit.*?, r\);)',r'\1 { \2 return; }',x) for x in O[a]]
a='00ae4488'; F[a]=[x.replace('o < t->n','t->n > o').replace('o >= t->n','t->n <= o') for x in O[a]]
a='00adf410'; F[a]=[O[a][0].replace('a.p = 2; a.r = 16; a.n[0] = 0;',y).replace('At a; At','At') for y in ('At a = {2, 16, {0}};','a.p = 2; a.n[0] = 0; a.r = 16;','a.r = 16; a.p = 2; a.n[0] = 0;','a.r = 16; a.n[0] = 0; a.p = 2;','a.n[0] = 0; a.r = 16; a.p = 2;')]
F[a][0]=F[a][0].replace('At a; At a =','At a =')
F[a]+=[O[a][0].replace('char n[8]; };','char n[8]; At() : p(2), r(16) { n[0] = 0; } };').replace('a.p = 2; a.r = 16; a.n[0] = 0;',''),O[a][0].replace('char n[8]; };','char n[8]; At() { p = 2; r = 16; n[0] = 0; } };').replace('a.p = 2; a.r = 16; a.n[0] = 0;',''),O[a][0].replace('t->mg = 0x6d757478; At a; a.p = 2; a.r = 16; a.n[0] = 0;','At a; a.p = 2; a.r = 16; a.n[0] = 0; t->mg = 0x6d757478;')]
for a in ('00ae21e4','00ae2330'):
  F[a]=[]
  for x in O[a]:
    y=x.replace('struct T { void* vt;','struct T { u32 vt;').replace('t->vt = VT','t->vt = (u32)VT').replace('extern u32 VT[]','extern char VT[]')
    F[a]+=[y,y.replace('if ((t->h.b <= 256))','if (unlikely(t->h.b <= 256))').replace('if (likely(t->h.b <= 256))','if (unlikely(t->h.b <= 256))')]
a='00ae4b2c'
for a in ('00ae4b2c','00ae4c3c'):
  F[a]=V('extern u32 VT[] __asm__("lbl_01366088");\nstruct H { char z[15]; u8 f; u32 z1; u32 s, o; };\n@1\nstruct T { u32 vt; char* p; u32 s; bool f; u32 z[13]; @2 b[64]; T(H* const* q); };\n'+X(a,'void fn_00c5f45c(u32*, const u32*)','void fn_00ae4638(T*)')+'T::T(H* const* q) @3 { H* h = *q; u32 a, b_; @0 fn_00ae4638(this); }\n// as ._ZN1TC1EPKP1H 0\n',['if (h->f == 0) { a = h->o; b_ = h->s; this->p = (char*)h + a; s = b_; f = false; } else { fn_00c5f45c(&a, &h->o); fn_00c5f45c(&b_, &h->s); this->p = (char*)h + a; s = b_; f = true; }','if (h->f == 0) { a = h->o; b_ = h->s; f = false; } else { fn_00c5f45c(&a, &h->o); fn_00c5f45c(&b_, &h->s); f = true; } this->p = (char*)h + a; s = b_;'],['struct C { char c; C() : c(0) {} };'],['C'],[': vt((u32)VT)'])
  F[a]+=[x.replace('C b[64]','char b[64]').replace(': vt((u32)VT)',': vt((u32)VT), b()') for x in F[a]]
a='00ae2704'; hd=O[a][0][:O[a][0].index('void f(T*')]; F[a]=[]
op='a = o.a; b = o.b; c = o.c; d = o.d; e = o.e;'
for p in (op,'a = o.a; d = o.d; e = o.e; b = o.b; c = o.c;','a = o.a; b = o.b; c = o.c; e = o.e; d = o.d;','d = o.d; e = o.e; a = o.a; b = o.b; c = o.c;','a = o.a; e = o.e; d = o.d; b = o.b; c = o.c;'):
  h=hd.replace(op,p)
  F[a]+=[h+x[x.index('void f(T*'):] for x in O[a][::2]]
F['00ae27d4']=F[a]
if __name__=='__main__': run(1000)
