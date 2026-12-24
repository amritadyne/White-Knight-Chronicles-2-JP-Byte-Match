from hc import hc
import sys
sp=lambda s:[x.strip()+';' for x in s.split(';') if x.strip()]
hc('00b49c4c','._Z1fP1AP1BP1O','extern "C" { u8 fn_00b895b0(u32); int fn_00b89588(u32); }\nextern const u8 tb[] __asm__("lbl_tb");\nstruct A { u16 a, b, c, d; }; struct B { int x[2]; u32 h; }; struct O { u16 a, b, c; u8 d, e; int f; };\nvoid f(A* a, B* b, O* o) { o->e = fn_00b895b0(b->h); int k = fn_00b89588(b->h); u32 i; int z; u8 v; u16 n = 0; @@ }',sp('i = a->b; z = k + a->d; o->b = n; v = tb[i]; o->f = z; o->d = v'),constraint=lambda o:o.index('i = a->b;')<o.index('v = tb[i];')<o.index('o->d = v;') and o.index('z = k + a->d;')<o.index('o->f = z;'))
