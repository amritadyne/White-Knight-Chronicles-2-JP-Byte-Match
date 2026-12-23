import dtt
from dt9 import *
Z='struct Z_ { ~Z_() {} };\n'
B12=(Z+R12+BK(1,12)); B20=(Z+R12+BK(2,20))
VB={'ref':lambda b:b.replace('struct Ref {','struct Ref : Z_ {'),'bk':lambda b:b.replace('struct Bk {','struct Bk : Z_ {')}
if __name__=='__main__':
 for v,f in VB.items():
  print(v)
  D('001f536c',f(B12)+'struct T;\nextern int G_x;\nextern "C" void fn_00bfe980(T*, u32, u32, u32, Ref*, void*, int);\nextern "C" T* fn_001f536c(T* t, u32 a, u32 b, u32 c) { Ref r; r.p = 0; fn_00bfe980(t, a, b, c, &r, &G_x, 0); return t; }\n','.fn_001f536c')
  D('000cd308',f(B20)+'struct T { char p[188]; int on; Ref r; int a, b; void set(const Ref& x, int k, int j); };\nvoid T::set(const Ref& x, int k, int j) { on = 1; r = x; b = j; a = k; }\n','._ZN1T3setERK3Refii')
  D('000cd308',f(B20)+'struct T { char p[188]; int on; Ref r; int a, b; void set(const Ref& x, int k, int j); };\nvoid T::set(const Ref& x, int k, int j) { on = 1; r = x; a = k; b = j; }\n','._ZN1T3setERK3Refii')
  D('000cd308',f(B20)+'struct T { char p[188]; int on; Ref r; int a, b; void set(const Ref& x, int k, int j); };\nvoid T::set(const Ref& x, int k, int j) { on = 1; r = x; b = k; a = j; }\n','._ZN1T3setERK3Refii')
  D('004d04cc',f(B20)+BS('000c3960','char q[56]; ')+'struct D : Bs { Ref r; virtual ~D(); };\nD::~D() {}\n')
  D('0069030c',f(B20)+'struct D { virtual ~D(); char q[148]; Ref r; };\nD::~D() {}\n')
  D('001f03b0',f(B12)+'extern "C" char* fn_00041bd0(void*);\nextern "C" u32 fn_000769b4(void*, char*, int, int, int, int);\nstruct Obj_ { int x; };\nextern Obj_ H_;\nstruct T { char p[7392]; Ref r; char q[512]; u32 id; };\nstruct M_ { char p[36]; void* a; char q[24]; T* t; };\nextern M_* M;\nextern "C" Ref fn_001f2288(void*, u32);\nextern "C" int fn_001f03b0(void* a) { T* t = M->t; void* o = M->a; u32 id = fn_000769b4(&H_, fn_00041bd0(a), 0, -1, 0, 0); Ref r = fn_001f2288(o, id); if (!r.p) return 1; t->r = r; t->id = id; return 0; }\n','.fn_001f03b0')
