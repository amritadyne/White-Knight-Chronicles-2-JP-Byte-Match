from dt1 import *
import itertools
D('00bd4750',EX('010591e8')+EX('010593e8')+EX('010593a8')+'struct Rt { virtual ~Rt() {} };\nstruct Em : Rt {};\nstruct Bs : Em { virtual ~Bs() {} char q[10620]; };\nstruct D : Bs { char m[1348]; void* mo; void* t; int z[3]; u8 on; virtual ~D(); };\nD::~D() { on = 0; if (mo) fn_010591e8(m); if (t) { fn_010593e8(t); fn_010593a8(t); t = 0; } }\n')
for ty in ('void* a; void* b; int c; int y[4]; int d;','int a; int b; void* c; int y[4]; void* d;'):
 for st in ('W','c = 0; W b = 0; d = 0; a = 0;','c = 0; b = 0; d = 0; a = 0; W','W c = 0; b = 0; d = 0; a = 0;'):
  if st=='W': continue
  for w in ('bits &= 0x07ffffffffffffffULL;','bits = bits << 5 >> 5;','f = 0;','f = 0; g = 0; h = 0; i = 0; j = 0;'):
   D('00177a10',EX('001768c4')+EX('0015ab1c')+'struct M { char p[24]; ~M() __asm__("fn_00bc5860"); };\nstruct Bv { virtual ~Bv() __asm__("fn_0015d82c"); char q[1292]; };\nstruct D : Bv { M m; '+ty+(' u64 bits;' if 'bits' in w else ' u64 f : 1, g : 1, h : 1, i : 1, j : 1, k : 59;' if 'g' in w else ' u64 f : 5, k : 59;')+' virtual ~D(); };\nD::~D() { '+st.replace('W',w)+' fn_001768c4(this); fn_0015ab1c(this); }\n')
