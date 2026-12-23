import hz1; from hz1 import *
F.clear()
B7=open(S+'/hkok/00b1e78c.cpp').read(); B7=B7[B7.index('#include'):B7.index('enum Ek')]
import re as _re
RD6='struct Rd { virtual void v0(); virtual void v1(); virtual bool v2(); virtual bool nx(int); virtual int en(); virtual void lv(); virtual int kd(); };\nextern "C" { bool fn_00ae4d4c(Rd*, u16*, u16*, u16*); void fn_00ae4e2c(Rd*, u32); bool fn_00ae5020(Rd*, float*, u32, u16, u16); }\n'+nt('void','fn_00b16784','void*,Rd*,void*')
W5={'a':'struct W5 { int a, b, c, d, e; W5() { e = 0; a = 0; b = 0; c = 0; d = 0; } };\n','b':'struct W4 { int a, b, c, d; W4() : a(0), b(0), c(0), d(0) {} };\nstruct W5 : W4 { int e; W5() : e(0) {} };\n','c':'struct W5 { int a, b, c, d, e; W5() : a(0), b(0), c(0), d(0), e(0) {} };\n'}
EL={'a':'struct El { W5 w; Bf b; El() {} };\n','b':'struct El { W5 w; Pn<char> b; El() {} };\n'}
FL={'m':' '.join('El a%d;'%(72+28*i) for i in range(16)),'v':'El a72[16];'}
A6={'a':'Bf a60; int a68;','b':'Bf a60; int a68;','c':'Ar<int> a60;'}
CT='Ob() { a68 = 0; bd.a.z2(); bd.b.z2(); } '
BA={'a':'struct Bo : stub_C { Bo() {} virtual ~Bo(); };\n','b':'struct Bo : stub_C { Vx a, b; Bo() { a.z2(); b.z2(); } virtual ~Bo(); };\n'}
def fb(q): return '{ u32 q6; }'
BODY={'a':'for (bool q = fn_00ae4d4c(r, &k, &x, &b); q; q = fn_00ae4d4c(r, &k, &x, &b)) { switch (k) { case 2: { float v[6]; if (fn_00ae5020(r, v, 6, x, b)) { %s } break; } default: fn_00ae4e2c(r, x); break; } }','b':'while (fn_00ae4d4c(r, &k, &x, &b)) { switch (k) { case 2: { float v[6]; if (fn_00ae5020(r, v, 6, x, b)) { %s } break; } default: fn_00ae4e2c(r, x); break; } }'}
SV={'a':'Vf p, q; p.f[0] = v[0]; p.f[1] = v[1]; p.f[2] = v[2]; q.f[0] = v[3]; q.f[1] = v[4]; q.f[2] = v[5]; o->a.q = p.q; o->b.q = q.q;','b':'o->a = Vx(v[0], v[1], v[2]); o->b = Vx(v[3], v[4], v[5]);'}
VX='struct Vx { Qd q; Vx() {} Vx(float x, float y, float z) { ((float*)this)[0] = x; ((float*)this)[1] = y; ((float*)this)[2] = z; } void z2() { Qd k = {0, 0, 0, 0}; q = k; } };\n'
assert 'struct Vx {' in B7
B8=_re.sub(r'struct Vx \{.*?\n','@@\n',B7,flags=_re.S).replace('@@\n',VX)
def mk(w,e,f,a,ba,bo,sv):
    ob='struct Ob : Bo { %sAr<Op> a48; %s %s Ob() { %s%s} virtual ~Ob(); };\n'%('' if ba=='b' else 'Vx a, b; ',A6[a],FL[f],'' if a=='c' else 'a68 = 0; ','' if ba=='b' else 'a.z2(); b.z2(); ')
    return B8+RD6+'union Vf { Qd q; float f[4]; };\n'+W5[w]+EL[e]+BA[ba]+ob+'Ob* f(void* t, Rd* r) { Ob* o = new Ob; u16 k, x, b; %s r->en(); while (r->nx(0)) { switch (r->kd()) { case 13: fn_00b16784(t, r, o); break; } } r->lv(); return o; }\n// as ._Z1fPvP2Rd 00b172ac\n'%(BODY[bo]%SV[sv])
for w in W5:
 for f in FL:
  for a in 'ac':
   for ba in BA:
     A_('00b172ac',w+'a'+f+a+ba+'aa',mk(w,'a',f,a,ba,'a','a'))
for e,bo,sv in (('b','a','a'),('a','b','a'),('a','a','b')):
     A_('00b172ac','a'+e+'maa'+bo+sv,mk('a',e,'m','a','a',bo,sv))
if __name__=='__main__': main()
