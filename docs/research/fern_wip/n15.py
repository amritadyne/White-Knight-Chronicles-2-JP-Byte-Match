from k3 import *
import os
S=os.environ['S']
print('-----')
VT=['typedef __vector float V4;\nunion U { V4 v; float f[4]; };\n','typedef __vector float V4;\nstruct U { union { V4 v; float f[4]; }; };\n']
CV={'a':'static inline V4 cv(V4 q) { U s, d; s.v = q; d.f[0] = s.f[0]; d.f[1] = s.f[1]; d.f[2] = s.f[2]; return d.v; }','b':'struct Vec3 { float x, y, z; };\nstatic inline V4 cv(const V4& q) { U s, d; s.v = q; *(Vec3*)&d = *(Vec3*)&s; return d.v; }','c':'struct Vec3 { float x, y, z; };\nstatic inline void c3(Vec3* a, const Vec3* b) { *a = *b; }\nstatic inline V4 cv(V4 q) { U s, d; s.v = q; c3((Vec3*)&d, (Vec3*)&s); return d.v; }','d':'struct Vec3 { float x, y, z; };\nstatic inline void c3(float* a, const float* b) { a[0] = b[0]; a[1] = b[1]; a[2] = b[2]; }\nstatic inline V4 cv(V4 q) { U s, d; s.v = q; c3(d.f, s.f); return d.v; }','e':'static inline void c3(float* a, float x, float y, float z) { a[0] = x; a[1] = y; a[2] = z; }\nstatic inline V4 cv(V4 q) { U s, d; s.v = q; c3(d.f, s.f[0], s.f[1], s.f[2]); return d.v; }','f':'struct Vq { __attribute__((aligned(16))) float x, y, z, w; Vq() { } Vq(V4 q) { *(V4*)this = q; } };\nstruct V3 { __attribute__((aligned(16))) float x, y, z; V3(const Vq& q) { x = q.x; y = q.y; z = q.z; } };\nstatic inline V4 cv(V4 q) { return *(V4*)&(const V3&)V3(Vq(q)); }'}
ORD=['o->a = cv(b[x]); o->f = g[x] != 0; o->c = cv(a[x]);','o->f = g[x] != 0; o->a = cv(b[x]); o->c = cv(a[x]);','o->a = cv(b[x]); o->c = cv(a[x]); o->f = g[x] != 0;','V4 t = cv(b[x]); V4 u = cv(a[x]); o->f = g[x] != 0; o->a = t; o->c = u;','o->f = g[x]; o->a = cv(b[x]); o->c = cv(a[x]);','bool z = g[x] != 0; o->a = cv(b[x]); o->f = z; o->c = cv(a[x]);']
fs=[];nm=[]
for v,c,o,b,g in itertools.product(VT,CV,ORD,range(4),('u8*','bool*','signed char*')):
    x='extern "C" { u16 fn_000b9700(void*); u16 fn_000b96f8(void*); }\n'+v+CV[c]+'\nstruct Out { bool f; V4 a, c; };\nstruct P { u32 v; u32 ff; u32 cnt; int tag; void* r; u32 w; void* m24; void* m28; V4* a; V4* b; u32* e; GT g; int go(void* k, u16 i, Out* o) const { '
    x+='if (fn_000b9700(k) <= i) return 0; u16 x = fn_000b96f8(k) + i; if (cnt <= x) return 0; '+['if (!m24) return 0; ','if (m24 == 0) return 0; ','if (!m24) return 0; { ','if (!(m24)) return 0; Out& q = *o; '][b]+OO(o) if 0 else 'if (fn_000b9700(k) <= i) return 0; u16 x = fn_000b96f8(k) + i; if (cnt <= x) return 0; if (!m24) return 0; '+o
    x+=' return 1; } };\nextern "C" int @(P* p, void* k, u16 i, Out* o) { return p->go(k, i, o); }\n'
    if b: continue
    fs.append(x.replace('GT',g)); nm.append((VT.index(v),c,ORD.index(o),g))
r=G('00bdddbc',fs,D=90,th=1); print(nm[r[1]]); print(r[3][-1500:])
