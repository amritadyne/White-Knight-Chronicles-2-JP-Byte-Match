from h69 import *
W='#include "wkc2.h"\n'
T={}
for (i,(ty,ini)),(j,st),(k,cp),(l,gl),br in itertools.product(enumerate([
 ('union V { vector float v; float f[4]; struct { float x, y, z, w; }; };','V c; c.v = (vector float){0,0,0,0}; c.w = 1.0f;'),
 ('union V { vector float v; float f[4]; struct { float x, y, z, w; }; };','V c; c.v = (vector float)vec_splat_u32(0); c.w = 1.0f;'),
 ('struct V { float x, y, z, w; };','V c; __builtin_memset(&c, 0, 16); c.w = 1.0f;'),
 ('struct V { float x, y, z, w; } __attribute__((aligned(16)));','V c; __builtin_memset(&c, 0, 16); c.w = 1.0f;'),
 ('struct V { union { struct { float x, y, z, w; }; float f[4]; }; };','V c = {{{0,0,0,1.0f}}};'),
 ('struct V { float f[4]; };','V c = {{0,0,0,1.0f}};'),
 ]),enumerate(['c.x = R->r / 255.0f; c.y = R->g / 255.0f; c.z = R->b / 255.0f;','c.x = R->r / 255.0f; c.z = R->b / 255.0f; c.y = R->g / 255.0f;']),enumerate(['g.o->col = *(D*)&c;','D* d = &g.o->col; *d = *(D*)&c;','__builtin_memcpy(&g.o->col, &c, 16);','D& d = g.o->col; d = *(D*)&c;']),enumerate(['int r_ = 0; if (g.list) { int i = fn_0003f9e4(v); X r_ = 1; } return r_;']),(0,1)):
  if 'f[4]; };' in ty and i==5: st=st.replace('c.x','c.f[0]').replace('c.y','c.f[1]').replace('c.z','c.f[2]')
  for dn,dt in enumerate(['struct D { float x, y, z, w; };','struct D { float f[4]; };','struct D { u32 f[4]; };']):
   s=W+'#include <altivec.h>\n'+ty+'\nstruct B { u8 r, g, b, a; }; '+dt+' struct R_ { char p[48]; B col; char q[4]; }; struct O { char p[108]; D col; }; struct G { char p[24]; O* o; R_* list; }; extern G g;\nextern "C" { int fn_0003f9e4(void*); int fn_001bd130(void* v) { '+gl.replace('X',('B* R = &g.list[i].col; '+ini if br else ini+' B* R = &g.list[i].col;')+' '+st+' '+cp)+' } }\n'
   T[f'{i}{j}{k}{l}{br}{dn}']=s
sv(0x1bd130,T,6)
