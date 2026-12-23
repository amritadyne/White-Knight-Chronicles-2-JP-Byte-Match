from dt1 import *
R='#include "wkc2_ref.h"\n\n'; D1='._ZN1DD1Ev'
if __name__=='__main__':
 D('0052f048',R+'struct D { Ref<1> r; ~D(); };\nD::~D() {}\n',D1)
 D('000cd308',R+'struct T { char p[188]; int on; Ref<2> r; int a, b; void set(const Ref<2>& x, int k, int j); };\nvoid T::set(const Ref<2>& x, int k, int j) { on = 1; r = x; a = k; b = j; }\n','._ZN1T3setERK3RefILi2EEii')
 D('004d04cc',R+BS('000c3960','char q[56]; ')+'struct D : Bs { Ref<2> r; virtual ~D(); };\nD::~D() {}\n')
 D('0069030c',R+'struct D { virtual ~D(); char q[148]; Ref<2> r; };\nD::~D() {}\n')
 D('004d285c',R+BS('000c3960','char q[3088]; ')+'struct D : Bs { Res a, b; virtual ~D(); };\nD::~D() {}\n')
 D('001f536c',R+'struct T;\nextern int G_x;\nextern "C" void fn_00bfe980(void*, u32, u32, u32, Ref<1>*, void*, int);\nextern "C" void* fn_001f536c(void* t, u32 a, u32 b, u32 c) { Ref<1> r; fn_00bfe980(t, a, b, c, &r, &G_x, 0); return t; }\n','.fn_001f536c')
 D('001f536c',R+'struct T { int x; };\nextern int G_x;\nextern "C" void fn_00bfe980(T*, u32, u32, u32, Ref<1>&, void*, int);\nextern "C" T* fn_001f536c(T* t, u32 a, u32 b, u32 c) { Ref<1> r; fn_00bfe980(t, a, b, c, r, &G_x, 0); return t; }\n','.fn_001f536c')
