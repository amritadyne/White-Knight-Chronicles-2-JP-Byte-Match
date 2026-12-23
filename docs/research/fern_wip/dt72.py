from dt69 import *
from sweep import *
if __name__=='__main__':
  nm=lambda o:'f' if o==4440 else 'g' if o==4653 else f'a[{(o-4328)//4}]'
  E=[4348,4356,4360,4364,4368,4372,4376,4380,4352,4328,4440,4332,4653,4344]
  nz='struct N { N() __asm__("fn_00047d7c"); int x; };\n'
  mk=lambda s:R+MF+nz+'struct GG { char p[16]; void* p16; };\nextern GG g_G;\nstruct D { int v; M m; int v2; N n; char q[4044]; int a[14]; char w[56]; u8 f; char w2[212]; u8 g; D(); };\nD::D() : m(this) { '+' '.join(s)+' }\n// as ._ZN1DC1Ev 0081bc34\n'
  climb('0081bc34',mk,[f'{nm(o)} = 0;' for o in E]+['g_G.p16 = this;'],45)
  show('0081bc34','build/try/sw/0081bc34_best.cpp')
