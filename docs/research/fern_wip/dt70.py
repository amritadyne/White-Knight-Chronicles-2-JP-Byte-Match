from dt69 import *
if __name__=='__main__':
  nn='struct N { N() __asm__("fn_00047d7c"); ~N() __asm__("fn_0004694c"); int x; };\n'
  def st(ret,a,args,th): return 'extern "C" '+ret+' __attribute__((noinline)) stub_'+a+'('+args+') { '+('stub_any();' if th else '__asm__("");')+(' return 0;' if ret!='void' else '')+' }\n'
  F1='N n; char z[4020]; int a4296, a4300, a4304; char y[12]; int a4320, a4324, a4328; int u; void* a4336; u8 b4340, b4341; char w[18]; int k; int a4364;'
  e='a4328 = -1; a4320 = -1; a4324 = -1; a4304 = 0; a4364 = 0; a4300 = 0;'
  it=[]
  for a in (0,1):
   for b in (0,1):
    for rt in ('void*','int'):
     for r2 in ('void','int'):
      it.append((f'{a}{b}{rt}{r2}',R+'extern "C" void stub_any();\n'+MF+nn+st(rt,'0068a704','void*',a)+st(r2,'0068b408','void*, int',b)+'struct D { M m; '+F1.replace('void* a4336',rt+' a4336')+' D(); };\nD::D() : m(this) { b4341 = 1; a4296 = 0; b4340 = 0; a4336 = stub_0068a704(this); stub_0068b408(this, 0); '+e+' }\n// as ._ZN1DC1Ev 0068fa14\n'))
  sweep('0068fa14',it,6)
  z=[4328,4332,4344,4348,4352,4356,4360,4364,4368,4372,4376,4380]
  it=[]
  nz='struct N { N() __asm__("fn_00047d7c"); int x; };\n'
  for o,b in enumerate(('a[0] = 0; f = 0; a[1] = 0; g = 0; a[4] = 0;','a[4] = 0; g = 0; a[1] = 0; f = 0; a[0] = 0;')):
   for pre in ('for (int i = 5; i < 14; i++) a[i] = 0;',' '.join(f'a[{i}] = 0;' for i in (5,7,8,9,10,11,12,13,6)),' '.join(f'a[{i}] = 0;' for i in (6,13,12,11,10,9,8,7,5)),'a[5] = 0; a[6] = 0; for (int i = 7; i < 14; i++) a[i] = 0;',' '.join(f'a[{i}] = 0;' for i in range(5,14))):
    for gs in ('g_G.p16 = this;',''):
     for od in (0,1):
      bd=gs+(b+pre if od else pre+b)+('' if gs else 'g_G.p16 = this;')
      it.append((bd,R+MF+nz+'struct GG { char p[16]; void* p16; };\nextern GG g_G;\nstruct D { int v; M m; N n; char q[4044]; int a[14]; char w[56]; u8 f; char w2[212]; u8 g; D(); };\nD::D() : m(this) { '+bd+' }\n// as ._ZN1DC1Ev 0081bc34\n'))
  sweep('0081bc34',it,4)
  N2='extern "C" void stub_any();\nstruct N { N() __asm__("stub_005ca5ec"); ~N() __asm__("stub_005ca4cc"); int x[83]; };\n__attribute__((noinline)) N::N() { stub_any(); }\n__attribute__((noinline)) N::~N() { stub_any(); }\n'
  it=[]
  for q in ('a = -1; g = 1; h = 0; b = 0; c = 0; d = 0; e = 0; f = 0;','a = -1; b = 0; c = 0; d = 0; e = 0; f = 0; g = 1; h = 0;','g = 1; a = -1; h = 0; b = 0; c = 0; d = 0; e = 0; f = 0;'):
   for w in ('struct D { M m; @','struct D { struct W { M m; W(void* q) : m(q) {} } m; @','struct P0 { M m; P0(void* q) : m(q) {} };\nstruct D : P0 { @'):
    dd=w.replace('@','char z[32]; I i[8]; char y[96]; N n; Q q; D(); };\n')+'D::D() : '+('P0' if 'P0' in w else 'm')+'(this) {}\n'
    it.append((q+w[:20],R+MF+N2+'extern "C" void fn_000368d4(void*, int);\nstruct Z2 { int a, b; Z2() { a = 0; b = 0; } };\nstruct I { char p[24]; Z2 a, b; char q[56]; };\nstruct Q { int a, b, c, d; u8 e, f, g; int h; Q() { '+q+' fn_000368d4(this, 0); } };\n'+dd+'// as ._ZN1DC1Ev 005ccbe4\n'))
  sweep('005ccbe4',it,4)
