from h69 import *
W='#include "wkc2.h"\n'
T={}
for (i,ini),(j,st),(k,cp),(l,gl) in itertools.product(enumerate(['C c = {0,0,0,1.0f};','C c = C();c.w = 1.0f;','C c; *(vector float*)&c = (vector float){0,0,0,0}; c.w = 1.0f;','C c; c.zero(); c.w = 1.0f;','C c(0);','C c = {0}; c.w = 1.0f;']),enumerate(['c.x = R->r / 255.0f; c.y = R->g / 255.0f; c.z = R->b / 255.0f;','c.x = (float)R->r / 255.0f; c.z = (float)R->b / 255.0f; c.y = (float)R->g / 255.0f;','c.set(R);']),enumerate(['g.o->col = c;','C2* d = &g.o->col; d->a[0] = ((u32*)&c)[0]; d->a[1] = ((u32*)&c)[1]; d->a[2] = ((u32*)&c)[2]; d->a[3] = ((u32*)&c)[3];','g.o->col = *(D*)&c;','__builtin_memcpy(&g.o->col, &c, 16);','D& d = g.o->col; d = *(D*)&c;']),enumerate(['int r_ = 0; if (g.list) { int i = fn_0003f9e4(v); X r_ = 1; } return r_;'])):
  ct='inline C() {} inline C(int) { x = y = z = 0; w = 1.0f; }' if i in(4,) else ''
  dt={0:'C',1:'C2',2:'D',3:'D',4:'D'}[k]
  s=W+'struct B { u8 r, g, b, a; }; struct D { float x, y, z, w; }; struct C2 { u32 a[4]; }; struct C { float x, y, z, w; '+ct+' inline void zero() { *(vector float*)this = (vector float){0,0,0,0}; } inline void set(B* R) { x = R->r / 255.0f; y = R->g / 255.0f; z = R->b / 255.0f; } }; struct R_ { char p[48]; B col; char q[4]; }; struct O { char p[108]; '+dt+' col; }; struct G { char p[24]; O* o; R_* list; }; extern G g;\nextern "C" { int fn_0003f9e4(void*); int fn_001bd130(void* v) { '+gl.replace('X','B* R = &g.list[i].col; '+ini+' '+st+' '+cp)+' } }\n'
  T[f'{i}{j}{k}{l}']=s
sv(0x1bd130,T,6)
