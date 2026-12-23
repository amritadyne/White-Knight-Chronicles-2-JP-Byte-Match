from dt67 import *
if __name__=='__main__':
  nn='struct N { N() __asm__("fn_00047d7c"); ~N() __asm__("fn_0004694c"); int x; };\n'
  F1='N n; char z[4020]; int a4296, a4300, a4304; char y[12]; int a4320, a4324, a4328; int u; void* a4336; u8 b4340, b4341; char w[18]; int k; int a4364;'
  BD='b4341 = 1; a4296 = 0; b4340 = 0; a4336 = stub_0068a704(this); stub_0068b408(this, 0); a4328 = -1; a4320 = -1; a4324 = -1; a4304 = 0; a4364 = 0; a4300 = 0;'
  LL=loc('void*','0068a704','void*')+loc('void','0068b408','void*, int').replace('return 0;','')
  Bb=F('000bf800','void','void*')+'struct Bs { Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); int x; void fin() { fn_000bf800(this); } };\n'
  B2='extern "C" { void fn_000bf7c0(void*); void fn_000bf80c(void*); void fn_000bf800(void*); }\nstruct Bs { Bs() { fn_000bf7c0(this); } virtual ~Bs() { fn_000bf80c(this); } int x; void fin() { fn_000bf800(this); } };\n'
  B3x='extern "C" { void fn_000bf7c0(void*); void fn_000bf80c(void*); void fn_000bf800(void*); }\nstruct Bs { int v[2]; Bs() { fn_000bf7c0(this); } ~Bs() { fn_000bf80c(this); } void fin() { fn_000bf800(this); } };\n'
  A={}
  for bn,b in (('ext',Bb),('inl',B2)):
   for mn,m in (('fin','struct M : Bs { char p[260]; void* o; M(void* q) { o = q; } virtual ~M() { fin(); } };\n'),
     ('Bsfin','struct M : Bs { char p[260]; void* o; M(void* q) : o(q) {} virtual ~M() { Bs::fin(); } };\n'),
     ('D*','struct D;\nstruct M : Bs { char p[260]; D* o; M(D* q) : o(q) {} virtual ~M() { fin(); } };\n'),
     ('D&','struct D;\nstruct M : Bs { char p[260]; D* o; M(D& q) : o(&q) {} virtual ~M() { fin(); } };\n'),
     ('tpl','struct D;\ntemplate <class T> struct Mt : Bs { char p[260]; T* o; Mt(T* q) : o(q) {} virtual ~Mt() { fin(); } };\ntypedef Mt<D> M;\n'),
     ('wrapo','struct Ow { void* o; Ow(void* q) : o(q) {} ~Ow() {} };\nstruct M : Bs { char p[260]; Ow o; M(void* q) : o(q) {} virtual ~M() { fin(); } };\n'),
     ('ptro','template <class T> struct Pt { T* o; Pt(T* q) { set(q); } void set(T* q) { o = q; } };\nstruct M : Bs { char p[260]; Pt<void> o; M(void* q) : o(q) {} virtual ~M() { fin(); } };\n'),
     ('rel','struct M : Bs { char p[260]; void* o; M(void* q) : o(q) {} void rel() { fin(); } virtual ~M() { rel(); } };\n')):
    for dn,d in Ds.items():
     if mn in ('D*','D&','tpl') and dn not in ('mem','init'): continue
     dd=d.replace('m(this)','m(*this)') if mn=='D&' else d
     A[f'{bn} {mn} {dn}']=R+b+m+nn+LL+dd.replace('@F@',F1).replace('@B@',BD)+'// as ._ZN1DC1Ev 0068fa14\n'
  sweep('0068fa14',list(A.items()),14)
