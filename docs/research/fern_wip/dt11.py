import dtt
from dt9 import *
D('0052f048',R12+BK(1,12)+'struct D { Ref r; ~D(); };\nD::~D() {}\n',D1)
D('001f536c',R12+BK(1,12)+'extern int G_x;\nextern "C" void fn_00bfe980(void*, u32, u32, u32, Ref*, void*, int);\nextern "C" void* fn_001f536c(void* t, u32 a, u32 b, u32 c) { Ref r; r.p = 0; fn_00bfe980(t, a, b, c, &r, &G_x, 0); return t; }\n','.fn_001f536c')
D('000cd308',R12+BK(2,20)+'struct T { char p[188]; int on; Ref r; int a, b; void set(const Ref& x, int k, int j); };\nvoid T::set(const Ref& x, int k, int j) { on = 1; r = x; b = j; a = k; }\n','._ZN1T3setERK3Refii')
D('000cd308',R12+BK(2,20)+'struct T { char p[188]; int on; Ref r; int a, b; void set(const Ref& x, int k, int j); };\nvoid T::set(const Ref& x, int k, int j) { on = 1; r = x; a = k; b = j; }\n','._ZN1T3setERK3Refii')
