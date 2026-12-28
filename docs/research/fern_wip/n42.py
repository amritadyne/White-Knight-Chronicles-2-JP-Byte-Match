from k3 import *
import os,sys
S=os.environ['S']
print('-----')
W0=''
# 00b82d90: 80-byte reset
E1='s->a0 = 0; s->a2 = 0; s->a4 = 4096; s->a6 = 4096; s->p8 = 0; s->f12 = 1.0f; s->f16 = 0.0f; s->f20 = 0.0f; s->p24 = 0; s->f28 = 1.0f; s->f32 = 0.0f; s->f36 = 0.0f; s->p40 = 0; s->f44 = 1.0f; s->h48 = 0; s->h50 = 0; s->h52 = 4096; s->h54 = 4096; s->i56 = 0; s->i60 = -256; s->i64 = 0; s->i68 = 0; s->i72 = 0; s->i76 = 0;'
R0='struct R { s16 a0, a2, a4, a6; %s p8; float f12, f16, f20; %s p24; float f28, f32, f36; %s p40; float f44; s16 h48, h50, h52, h54; int i56, i60, i64, i68, i72, i76; };\n'
Q0='struct Q { s16 a, b, c, d; }; struct M3 { P p; float x, y; };'
fs=[]
for t in ('void*','u32','int'):
    h=R0%(t,t,t)
    fs.append(h+'extern "C" void @(R* s) { '+E1+' }\n')
    fs.append(h.replace('int i56','u32 i56')+'extern "C" void @(R* s) { '+E1+' }\n')
    # matrix-like: rows
    for o in (0,1,2):
        rows='struct M { %s p8; float f12, f16, f20; %s p24; float f28, f32, f36; %s p40; float f44; '%(t,t,t)+['void id() { p8 = 0; f12 = 1.0f; f16 = 0.0f; f20 = 0.0f; p24 = 0; f28 = 1.0f; f32 = 0.0f; f36 = 0.0f; p40 = 0; f44 = 1.0f; }','void id() { f12 = f28 = f44 = 1.0f; p8 = p24 = p40 = 0; f16 = f20 = f32 = f36 = 0.0f; }','void id() { p8 = 0; p24 = 0; p40 = 0; f12 = 1.0f; f28 = 1.0f; f44 = 1.0f; f16 = 0.0f; f20 = 0.0f; f32 = 0.0f; f36 = 0.0f; }'][o]+' };\n'
        fs.append('struct H { s16 a, b, c, d; void z() { a = 0; b = 0; c = 4096; d = 4096; } };\n'+rows+'struct R { H h; M m; H k; int i56, i60, i64, i68, i72, i76; void go() { h.z(); m.id(); k.z(); i56 = 0; i60 = -256; i64 = 0; i68 = 0; i72 = 0; i76 = 0; } };\nextern "C" void @(R* s) { s->go(); }\n')
for f in (['-O2'],['-O3']): r=G('00b82d90',fs,fl=f,D=60,th=4)
# 00b5b088
B='struct E { u16 h; int a, b; };\nstruct Sr { int z[4]; int o16; int z2[3]; int o32; int n36; int z3[2]; int o48; int z4[3]; E e[3]; };\nstruct D { char* a; char* b; char* c; int n; u16 h[3]; int x[3]; int y[3]; };\n'
fs=[]
for i in range(4):
    b=['char* p = (char*)s + s->o16; d->a = p; d->c = p + s->o32; d->b = p + s->o48; d->n = s->n36; for (int i = 0; i < 3; i++) { d->h[i] = s->e[i].h; d->x[i] = s->e[i].a; d->y[i] = s->e[i].b; }','char* p = (char*)s + s->o16; d->a = p; d->b = p + s->o48; d->c = p + s->o32; d->n = s->n36; for (int i = 0; i < 3; i++) { const E* e = &s->e[i]; d->h[i] = e->h; d->x[i] = e->a; d->y[i] = e->b; }','d->a = (char*)s + s->o16; d->c = d->a + s->o32; d->b = d->a + s->o48; d->n = s->n36; const E* e = &s->e[0]; d->h[0] = e->h; d->x[0] = e->a; d->y[0] = e->b; e = &s->e[1]; d->h[1] = e->h; d->x[1] = e->a; d->y[1] = e->b; e = &s->e[2]; d->h[2] = e->h; d->x[2] = e->a; d->y[2] = e->b;','char* p = (char*)s + s->o16; d->a = p; d->c = p + s->o32; d->b = p + s->o48; d->n = s->n36; const E* e = &s->e[0]; d->h[0] = e->h; d->x[0] = e->a; d->y[0] = e->b; const E* f = &s->e[1]; d->h[1] = f->h; d->x[1] = f->a; d->y[1] = f->b; const E* g = &s->e[2]; d->h[2] = g->h; d->x[2] = g->a; d->y[2] = g->b;'][i]
    for sg in ('Sr* s, D* d','const Sr* s, D* d'):
        q=b if 'const' not in sg else b.replace('(char*)s','(char*)(u32)s')
        fs.append(B+'extern "C" void @(%s) { %s }\n'%(sg,q))
for f in (['-O2'],['-O3'],['-O2','-fno-strict-aliasing']): r=G('00b5b088',fs,fl=f,D=60,th=4)
