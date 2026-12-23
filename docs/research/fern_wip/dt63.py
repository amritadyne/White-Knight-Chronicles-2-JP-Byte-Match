from dt52 import *
if __name__=='__main__':
  X=X0%12
  RN='struct RefI2 { int k; char** a; };\nstruct Rk : Ref<%d> { Rk(RefBlock<%d>* q) { p = q; if (p) p->addref(); } };\nstatic inline char* dat(RefBlock<%d>* p) { RefI2* i = (RefI2*)p->e; return *i->a + i->k; }\n'
  for o in ('u32 n','int n'):
   D('00be0ba4',R+RN%(2,2,2)+'extern "C" { RefBlock<2>* fn_00be0b54(void*, u32); void fn_00bc4b40(void*, void*, u32); void fn_010566b4(void*, u32); }\nextern "C" Rk fn_00be0ba4(void* a, void* b, u32 n) { Rk r(fn_00be0b54(a, n)); char* d = dat(r.p); fn_00bc4b40(d, b, (n + 15) & ~15); fn_010566b4(d, n); return r; }\n','.fn_00be0ba4')
  D('000f1a44',R+RN%(1,1,1)+'struct O { O() __asm__("fn_00bc4840"); ~O() __asm__("fn_00bc4870"); int p[4]; };\nextern "C" { u32 fn_00bc4850(O*); RefBlock<1>* fn_00bdf1e8(void*, u32); void fn_00bc4860(void*, u32, O*); }\nextern "C" Rk fn_000f1a44(void*, void*, void* h) { O o; u32 n = fn_00bc4850(&o); Rk r(fn_00bdf1e8(h, n)); fn_00bc4860(dat(r.p), n, &o); return r; }\n','.fn_000f1a44')
  Z=' '.join(f'q->a[{i}] = 0;' for i in (9,0,1,2,3,4,5,6,7,8))
  Z2=' '.join(f'a[{i}] = 0;' for i in range(10))
  for z in (Z,'q->cl();'):
   for c in ('if (!fn_0055b318(&x) || f <= 1.5f) { @ } else fn_00557578(&x, 1);','if (fn_0055b318(&x) && f > 1.5f) { fn_00557578(&x, 1); } else { @ }','if (fn_0055b318(&x) && f > 1.5f) { fn_00557578(&x, 1); return; } @'):
    D('005b6fbc',R+X+B3+'struct M1 { int a[10]; void cl() { '+Z2+' } };\nextern "C" { float fn_005a2b4c(int); X fn_005526b4(); void fn_00557578(X*, int); }\nextern "C" void fn_005b6fbc(void*, M1** m) { float f = fn_005a2b4c((*m)->a[2]); X x = fn_005526b4(); '+c.replace('@','M1* q = *m; '+z+' if (fn_0055b318(&x)) fn_00557578(&x, 0);')+' }\n','.fn_005b6fbc')
  V='struct V3 { float x, y, z; V3() : x(0.0f), y(0.0f), z(0.0f) {} };\nstruct W { W() __asm__("fn_005249a4"); int a[8]; };\n'
  D('0051aa1c',R+V+'struct Bs { Bs(int, int) __asm__("fn_0051a6d0"); virtual ~Bs() __asm__("fn_005195c8"); char q[60]; };\nstruct Sg { W w; V3 a, b, c; };\nstruct D : Bs { V3 o; Sg s[3]; W e; int i, j; D(); virtual ~D(); };\nD::D() : Bs(13, 1), i(-1), j(-1) {}\n','._ZN1DC1Ev')
  D('0050a2ac',R+F('000bf800','void','void*')+'struct Bs { Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); int x; };\nstruct M : Bs { char p[256]; void* o; M(void* q) { o = q; } virtual ~M() { fn_000bf800(this); } };\nstruct A { A() __asm__("fn_0050f1cc"); ~A() __asm__("fn_0050bf68"); char p[992]; };\nstruct B { B() __asm__("fn_004e2334"); ~B() __asm__("fn_004e2f60"); char p[164]; };\nstruct C { C() __asm__("fn_004dfde4"); int x[7]; };\nstruct D { virtual void f(); M m; char z[12]; A a; B b; C c; double d; u64 u1 : 1, u2 : 1, u3 : 1, u4 : 61; u32 v1 : 1, v2 : 1, v3 : 1, v4 : 29; D(); };\nD::D() : m(this) { }\n','._ZN1DC1Ev')
