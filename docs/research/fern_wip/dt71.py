from dt69 import *
from sweep import show
import itertools
def st(ret,a,args,th): return 'extern "C" '+ret+' __attribute__((noinline)) stub_'+a+'('+args+') { '+('stub_any();' if th else '__asm__("");')+(' return 0;' if ret!='void' else '')+' }\n'
if __name__=='__main__':
  nn='struct N { N() __asm__("fn_00047d7c"); ~N() __asm__("fn_0004694c"); int x; };\n'
  F1='N n; char z[4020]; int a4296, a4300, a4304; char y[12]; int a4320, a4324, a4328; int u; void* a4336; u8 b4340, b4341; char w[18]; int k; int a4364;'
  it=[]
  for p in itertools.permutations(('a4328 = -1;','a4320 = -1;','a4324 = -1;')):
   for q in itertools.permutations(('a4304 = 0;','a4364 = 0;','a4300 = 0;')):
    for m in ((0,0,0,1,1,1),(1,0,0,0,1,1),(1,1,1,0,0,0),(1,0,1,0,1,0),(0,1,0,1,0,1),(1,0,0,1,0,1)):
     P=list(p);Q=list(q); e=' '.join((Q if x else P).pop(0) for x in m)
     it.append((e,R+'extern "C" void stub_any();\n'+MF+nn+st('void*','0068a704','void*',0)+st('void','0068b408','void*, int',1)+'struct D { M m; '+F1+' D(); };\nD::D() : m(this) { b4341 = 1; a4296 = 0; b4340 = 0; a4336 = stub_0068a704(this); stub_0068b408(this, 0); '+e+' }\n// as ._ZN1DC1Ev 0068fa14\n'))
  sweep('0068fa14',it,2)
  N2='extern "C" void stub_any();\nstruct N { N() __asm__("stub_005ca5ec"); ~N() __asm__("stub_005ca4cc"); int x[83]; };\n__attribute__((noinline)) N::N() { __asm__(""); }\n__attribute__((noinline)) N::~N() { stub_any(); }\n'
  it=[]
  for q in ('a = -1; g = 1; h = 0; b = 0; c = 0; d = 0; e = 0; f = 0;','a = -1; b = 0; c = 0; d = 0; e = 0; f = 0; g = 1; h = 0;','g = 1; a = -1; h = 0; b = 0; c = 0; d = 0; e = 0; f = 0;'):
    it.append((q,R+MF+N2+'extern "C" void fn_000368d4(void*, int);\nstruct Z2 { int a, b; Z2() { a = 0; b = 0; } };\nstruct I { char p[24]; Z2 a, b; char q[56]; };\nstruct Q { int a, b, c, d; u8 e, f, g; int h; Q() { '+q+' fn_000368d4(this, 0); } };\nstruct D { M m; char z[32]; I i[8]; char y[96]; N n; Q q; D(); };\nD::D() : m(this) {}\n// as ._ZN1DC1Ev 005ccbe4\n'))
  r=sweep('005ccbe4',it,2); show('005ccbe4',r[0][2])
  it=[]
  nz='struct N { N() __asm__("fn_00047d7c"); int x; };\n'
  E=[4348,4356,4360,4364,4368,4372,4376,4380,4352,4328,4440,4332,4653,4344]
  nm=lambda o:'f' if o==4440 else 'g' if o==4653 else f'a[{(o-4328)//4}]'
  Z4='struct Z4 { int a, b, c, d; }; '
  for lab,b in {'emit':E,'rev':E[::-1],'rot':E[-1:]+E[:-1],'sort':sorted(E),'rsort':sorted(E)[::-1],'a':[4344,4653,4332,4440,4328,4352,4348]+E[1:8],'b':[4344,4653,4332,4440,4328,4352]+E[1:8]+[4348],'c':[4328,4440,4332,4653,4344,4348,4352]+E[1:8],'d':[4328,4440,4332,4653,4344,4352]+E[1:8]+[4348],'e':E[1:8]+[4352,4328,4440,4332,4653,4344,4348],'f':E[1:]+[4348]}.items():
   for gs in (0,1,2):
     s=[f'{nm(o)} = 0;' for o in b]
     if gs==0: s=['g_G.p16 = this;']+s
     elif gs==1: s=s+['g_G.p16 = this;']
     else: s=s[:-1]+['g_G.p16 = this;']+s[-1:]
     it.append((lab+str(gs),R+MF+nz+'struct GG { char p[16]; void* p16; };\nextern GG g_G;\nstruct D { int v; M m; int v2; N n; char q[4044]; int a[14]; char w[56]; u8 f; char w2[212]; u8 g; D(); };\nD::D() : m(this) { '+' '.join(s)+' }\n// as ._ZN1DC1Ev 0081bc34\n'))
  r=sweep('0081bc34',it,3); show('0081bc34',r[0][2])
