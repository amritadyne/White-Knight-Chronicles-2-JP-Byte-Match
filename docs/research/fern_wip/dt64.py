from dt52 import *
if __name__=='__main__':
  X=X0%12
  RN='struct RefI2 { int k; char** a; };\nstruct Rk : Ref<%d> { Rk(RefBlock<%d>* q) { p = q; if (p) p->addref(); } };\nstatic inline char* dat(RefBlock<%d>* p) { RefI2* i = (RefI2*)p->e; return *i->a + i->k; }\n'
  if 1:
   pass
  D('000f1a44',R+RN%(1,1,1)+'struct O { O() __asm__("fn_00bc4840"); ~O() __asm__("fn_00bc4870"); int p[16]; };\nextern "C" { u32 fn_00bc4850(O*); RefBlock<1>* fn_00bdf1e8(void*, u32); void fn_00bc4860(void*, u32, O*); }\nextern "C" Rk fn_000f1a44(void*, void*, void* h) { O o; u32 n = fn_00bc4850(&o); Rk r(fn_00bdf1e8(h, n)); fn_00bc4860(dat(r.p), n, &o); return r; }\n','.fn_000f1a44')
  Z=' '.join(f'q->a[{i}] = 0;' for i in (9,0,1,2,3,4,5,6,7,8))
  Z2=' '.join(f'a[{i}] = 0;' for i in range(10))
  for z in (Z,'q->cl();'):
   for c in ('if (!fn_0055b318(&x) || f >= 1.5f) { @ } else fn_00557578(&x, 1);','if (fn_0055b318(&x) && !(f >= 1.5f)) { fn_00557578(&x, 1); } else { @ }','if (fn_0055b318(&x) && !(f >= 1.5f)) { fn_00557578(&x, 1); return; } @'):
    D('005b6fbc',R+X+B3+'struct M1 { int a[10]; void cl() { '+Z2+' } };\nextern "C" { float fn_005a2b4c(int); X fn_005526b4(); void fn_00557578(X*, int); }\nextern "C" void fn_005b6fbc(void*, M1** m) { float f = fn_005a2b4c((*m)->a[2]); X x = fn_005526b4(); '+c.replace('@','M1* q = *m; '+z+' if (fn_0055b318(&x)) fn_00557578(&x, 0);')+' }\n','.fn_005b6fbc')
  V='struct V3 { float x, y, z; V3() : x(0.0f), y(0.0f), z(0.0f) {} };\nstruct W { W() __asm__("fn_005249a4"); int a[8]; };\n'
