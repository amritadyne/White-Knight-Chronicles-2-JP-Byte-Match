from dt52 import *
if __name__=='__main__':
  X=X0%12
  for r in ('bool r = fn_00563c90(t, &x, k) && n != fn_00558c98(&x); fn_0003fab4(b + 1, r);',):
   D('0033701c',R+X+'extern "C" { void* fn_0003f9e4(void*); int fn_0003f9e4i(void*) __asm__("fn_0003f9e4"); void* fn_0054bb50(); int fn_00189f14(void*); u8 fn_00563c90(void*, X*, u16); int fn_00558c98(X*); void fn_0003fab4(void*, int); }\nstruct L8 { int a, b; };\nextern "C" int fn_0033701c(L8* a) { L8* b = a + 1; void* p = fn_0003f9e4(a); int n = fn_0003f9e4i(b); void* t = fn_0054bb50(); if (!t) return 0; u16 k = fn_00189f14(p); if (!k) return 0; X x; '+r+' return 1; }\n','.fn_0033701c')
