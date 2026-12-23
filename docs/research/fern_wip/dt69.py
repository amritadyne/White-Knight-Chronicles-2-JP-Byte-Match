from dt52 import *
from sweep import sweep
import itertools
MF=F('000bf800','void','void*')+'struct Bs { Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); int x; void fin() { fn_000bf800(this); } };\nstruct M : Bs { char p[260]; void* o; M(void* q) { o = q; } virtual ~M() { fin(); } };\n'
if __name__=='__main__':
  nn='struct N { N() __asm__("fn_00047d7c"); ~N() __asm__("fn_0004694c"); int x; };\n'
  LL=loc('void*','0068a704','void*')+loc('void','0068b408','void*, int').replace('return 0;','')
  F1='N n; char z[4020]; int a4296, a4300, a4304; char y[12]; int a4320, a4324, a4328; int u; void* a4336; u8 b4340, b4341; char w[18]; int k; int a4364;'
  it=[]
  for p in itertools.permutations(('b4341 = 1;','a4296 = 0;','b4340 = 0;')):
   for t in ('a4336 = stub_0068a704(this);','void* q = stub_0068a704(this); a4336 = q;'):
    for e in ('a4304 = 0; a4328 = -1; a4320 = -1; a4324 = -1; a4364 = 0; a4300 = 0;','a4328 = -1; a4320 = -1; a4324 = -1; a4304 = 0; a4364 = 0; a4300 = 0;','a4328 = -1; a4304 = 0; a4320 = -1; a4324 = -1; a4364 = 0; a4300 = 0;'):
     it.append((' '.join(p)+t+e,R+MF+nn+LL+'struct D { M m; '+F1+' D(); };\nD::D() : m(this) { '+' '.join(p)+t+' stub_0068b408(this, 0); '+e+' }\n// as ._ZN1DC1Ev 0068fa14\n'))
  r=sweep('0068fa14',it,3)
  # 0081bc34
  z=[4328,4332,4344,4348,4352,4356,4360,4364,4368,4372,4376,4380]
  it=[]
  for f in ('z','l'):
   for o in (0,1,2):
    s=' '.join(f'a[{(i-4328)//4}] = 0;' for i in z)
    b=[s+' f = 0; g = 0;','f = 0; g = 0; '+s,'f = 0; '+s+' g = 0;'][o]
    for gg in ('extern GG g_G;','extern GG* g_Gp;\n#define g_G (*g_Gp)\n'):
     for pos in (0,1):
      gs='g_G.p16 = this;'
      it.append((f'{o}{gg[:12]}{pos}',R+MF+nn.replace('~N() __asm__("fn_0004694c"); ','')+'struct GG { char p[16]; void* p16; };\n'+gg+'\nstruct D { M m; N n; char q[4052]; int a[14]; char w[56]; u8 f; char w2[212]; u8 g; D(); };\nD::D() : m(this) { '+(gs+' '+b if pos else b+' '+gs)+' }\n// as ._ZN1DC1Ev 0081bc34\n'))
  r=sweep('0081bc34',it,3)
  Z2='struct Z2 { int a, b; Z2() { b = 0; a = 0; } };\nstruct I { char p[24]; Z2 a, b; char q[56]; };\nstruct Q { int a, b, c, d; u8 e, f, g; int h; Q() { @ fn_000368d4(this, 0); } };\nextern "C" void fn_000368d4(void*, int);\n'
  N2='extern "C" void stub_any();\nstruct N { N() __asm__("stub_005ca5ec"); ~N() __asm__("stub_005ca4cc"); int x[83]; };\n__attribute__((noinline)) N::N() { stub_any(); }\n__attribute__((noinline)) N::~N() { stub_any(); }\n'
  it=[]
  for q in ('a = -1; g = 1; h = 0; b = 0; c = 0; d = 0; e = 0; f = 0;','h = 0; b = 0; c = 0; d = 0; e = 0; f = 0; a = -1; g = 1;'):
   for zz in ('b = 0; a = 0;','a = 0; b = 0;'):
    for iz in ('struct Z2 { int a, b; Z2() { %s } };'%zz,):
     it.append((q+zz,R+MF+N2+'extern "C" void fn_000368d4(void*, int);\n'+Z2.replace('@',q).replace('struct Z2 { int a, b; Z2() { b = 0; a = 0; } };',iz)+'struct D { M m; char z[32]; I i[8]; char y[96]; N n; Q q; D(); };\nD::D() : m(this) {}\n// as ._ZN1DC1Ev 005ccbe4\n'))
  r=sweep('005ccbe4',it,3)
