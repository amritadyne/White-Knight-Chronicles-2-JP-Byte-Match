from dt34 import *
if __name__=='__main__':
  X=X0%12
  pre=R+X+'struct N { char p[16]; u64 f : 18, g : 1, h : 45; };\nextern void* g_p;\n'+loc('u8','0023a83c','void*, void*, N**, N**, X*')+loc('u8','002468d8','void*, N*, N*, X*, u8, u8')
  for d in ('N* m = 0; N* n = 0;','N* n = 0; N* m = 0;','N* n; N* m; m = 0; n = 0;','N* m; N* n; m = 0; n = 0;'):
    b='if (stub_0023a83c(p, a, &m, &n, &x)) r = stub_002468d8(p, m, n, &x, b, @);'
    D('0024722c',pre+'extern "C" int fn_0024722c(void* a, u8 b) { int r = 0; void* p = g_p; if (p) { '+d+' X x; '+b.replace('@','n->g')+' } return r; }\n','.fn_0024722c')
    D('00247120',pre+'extern "C" int fn_00247120(void* a, u8 b, u8 c) { int r = 0; void* p = g_p; if (p) { '+d+' X x; '+b.replace('@','c')+' } return r; }\n','.fn_00247120')
  Y='extern "C" X fn_00563dcc(void*, u16);\nextern "C" void* fn_0054bb50();\nextern "C" void fn_00c2e09c(void*);\nextern "C" void fn_00557d00(X*, void*);\nstruct Y { char p[40]; u16 h; Y() __asm__("fn_00c2e09c"); };\n'
  for nn in (12,):
   for b in ('u16 r = 0; void* p = fn_0054bb50(); if (p) { X x = fn_00563dcc(p, k); if (fn_0055b318(&x)) { Y y; fn_00557d00(&x, &y); r = y.h; } } return r;','int r = 0; void* p = fn_0054bb50(); if (p) { X x = fn_00563dcc(p, k); if (fn_0055b318(&x)) { Y y; fn_00557d00(&x, &y); r = y.h; } } return r;','int r = 0; void* p = fn_0054bb50(); if (p != 0) { X x = fn_00563dcc(p, k); Y y; if (fn_0055b318(&x)) { fn_00557d00(&x, &y); r = y.h; } } return r;'):
    D('0054ae24',R+X+B3+Y+'extern "C" int fn_0054ae24(u16 k) { '+b+' }\n','.fn_0054ae24')
