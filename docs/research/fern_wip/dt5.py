from dt1 import *
D('00c2cfe4',open('build/try/dt/00c2cfe4.cpp').read().split('fn_01056574");\n',1)[1].split('// as')[0].replace('fn_00035ad4(int)','fn_00035ad4(u32)').replace('extern "C" void stub_any();\n',''))
for perm in ((0,1,2),):
  D('00bd4750',EX('010591e8')+EX('010593e8')+EX('010593a8')+'struct Mx { char p[1348]; int on; ~Mx() { if (on) fn_010591e8(this); } };\nstruct Rt { virtual ~Rt() {} };\nstruct Bs : Rt { virtual ~Bs() {} char q[10620]; };\nstruct D : Bs { char m[1348]; int mo; void* t; int z[3]; u8 on; virtual ~D(); void a() { if (mo) fn_010591e8(m); } void b() { if (t) { fn_010593e8(t); fn_010593a8(t); t = 0; } } };\nD::~D() { on = 0; a(); b(); }\n')
for o in ('b = 0; a = 0; f = 0; d = 0; c = 0;','c = 0; b = 0; d = 0; a = 0; f = 0;','a = 0; b = 0; c = 0; d = 0; f = 0;'):
 for ty in ('int a; void* b; int c; u8 y[16]; int d;','void* a; void* b; int c; u8 y[16]; int d;'):
  D('00177a10',EX('001768c4')+EX('0015ab1c')+'struct M { char p[24]; ~M() __asm__("fn_00bc5860"); };\nstruct Bv { virtual ~Bv() __asm__("fn_0015d82c"); char q[1292]; };\nstruct D : Bv { M m; '+ty+' u64 f : 5; u64 g : 59; virtual ~D(); };\nD::~D() { '+o+' fn_001768c4(this); fn_0015ab1c(this); }\n')
