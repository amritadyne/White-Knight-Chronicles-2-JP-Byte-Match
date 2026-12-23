from h69 import *
W='#include "wkc2.h"\n#include <altivec.h>\n'
T={}
for (i,ini),(j,st),(k,cp),(o,od),al,(dn,dt) in itertools.product(enumerate(['V c; __builtin_memset(&c, 0, 16); c.f[3] = 1.0f;','V c; *(vector float*)c.f = (vector float)vec_splat_u32(0); c.f[3] = 1.0f;','V c; *(vector unsigned*)c.f = vec_splat_u32(0); c.f[3] = 1.0f;','V c = {{0,0,0,1.0f}};','V c = {{0}}; c.f[3] = 1.0f;']),
 enumerate(['c.f[0] = R->r / 255.0f; c.f[1] = R->g / 255.0f; c.f[2] = R->b / 255.0f;','c.f[0] = R->r / 255.0f; c.f[2] = R->b / 255.0f; c.f[1] = R->g / 255.0f;','c.set(R);']),
 enumerate(['*d = *(D*)&c;','d->f[0] = ((T*)&c)[0]; d->f[1] = ((T*)&c)[1]; d->f[2] = ((T*)&c)[2]; d->f[3] = ((T*)&c)[3];','for (int q = 0; q < 4; q++) d->f[q] = ((T*)&c)[q];']),
 enumerate(['D* d = &g.o->col; R* INI ST CP','R* INI ST D* d = &g.o->col; CP','INI R* ST D* d = &g.o->col; CP','INI D* d = &g.o->col; R* ST CP']),('','__attribute__((aligned(16)))'),enumerate(['float','u32'])):
   x=od.replace('R*','B* R = &g.list[i].col;').replace('INI',ini).replace('ST',st).replace('CP',cp).replace('T*',dt+'*')
   T[f'{i}{j}{k}{o}{al[:1]}{dn}']=W+'struct B { u8 r, g, b, a; }; struct V { float f[4]; inline void set(B* R) { f[0] = R->r / 255.0f; f[1] = R->g / 255.0f; f[2] = R->b / 255.0f; } }'+al+'; struct D { '+dt+' f[4]; }; struct R_ { char p[48]; B col; char q[4]; }; struct O { char p[108]; D col; }; struct G { char p[24]; O* o; R_* list; }; extern G g;\nextern "C" { int fn_0003f9e4(void*); int fn_001bd130(void* v) { int r_ = 0; if (g.list) { int i = fn_0003f9e4(v); '+x+' r_ = 1; } return r_; } }\n'
r=sorted(E3(0x1bd130,T)); seen=set(); print(len(r),[x[2][-300:] for x in r if x[0]>1e8][:1])
for x in r:
    if x[1][:3] not in seen and x[0]<1e8 and len(seen)<12: seen.add(x[1][:3]); print(x[0],x[1],end=' ')
sv(0x1bd130,T,1)
