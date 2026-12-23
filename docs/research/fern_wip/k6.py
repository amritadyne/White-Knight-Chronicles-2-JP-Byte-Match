import k5; from k5 import *
import re
o=dict(F); F.clear()
C0='g = (d->a & 32) ? 1 : 2; b = d->f; c = d->c; this->d = d->d; a = d->g; e = d->e;'
CT=[('Sm(u8 kk, D* d) : z(0), k(kk) { %s }'%C0,'D* d = fn_00b63400(p); Sm s(fn_00b7798c(d->a & 159), d);'),
('Sm(u8 kk, D* d) { k = kk; %s z = 0; }'%C0,'D* d = fn_00b63400(p); Sm s(fn_00b7798c(d->a & 159), d);'),
('Sm(u8 kk, u8 gg, u32 bb, u16 cc, u16 dd, u32 aa, u8 ee) : z(0), k(kk), a(aa), b(bb), c(cc), d(dd), e(ee), g(gg) {}','D* d = fn_00b63400(p); Sm s(fn_00b7798c(d->a & 159), (d->a & 32) ? 1 : 2, d->f, d->c, d->d, d->g, d->e);'),
('Sm(u8 kk, u8 gg, u32 bb, u16 cc, u16 dd, u32 aa, u8 ee) { k = kk; g = gg; b = bb; c = cc; d = dd; a = aa; e = ee; z = 0; }','D* d = fn_00b63400(p); Sm s(fn_00b7798c(d->a & 159), (d->a & 32) ? 1 : 2, d->f, d->c, d->d, d->g, d->e);')]
for ct,mk in CT:
  for tail in ('Op(0)',):
    for st in (0,1,2):
        a='static inline void sw(Q* q, u8 i, void* p) { if (p) { '+mk+' fn_00b7b0e8(q, i, &s); } else fn_00b7b0e8(q, i, 0); }\n'
        b='static inline void sw(Q* q, void* p) { if (p) { '+mk+' fn_00b78d88(q, &s); } else fn_00b78d88(q, 0); }\n'
        if st==1: a=a.replace('} else fn_00b7b0e8(q, i, 0); }','return; } fn_00b7b0e8(q, i, 0); }'); b=b.replace('} else fn_00b78d88(q, 0); }','return; } fn_00b78d88(q, 0); }')
        if st==2: a=a.replace('(Q* q, u8 i','(Q& r, u8 i').replace('(q, ','(&r, '); b=b.replace('(Q* q, ','(Q& r, ').replace('(q, ','(&r, ')
        ar='*t->q' if st==2 else 't->q'
        for w,q in enumerate(('fn_00b8313c(t->q->p + 104);','')):
            u='Q* q = t->q; ' ; z=q or 'fn_00b8313c(q->p + 104);'
            ad('00b585a0','._Z1fP1TiPv',SM%('',ct)+a+'void f(T* t, int i, void* p) { '+u+'sw(%s, i, p); '%('*q' if st==2 else 'q')+z+' t->h[i] = '+tail+'; }')
            ad('00b590c4','._Z1fP1TPv',SM%('',ct)+b+'void f(T* t, void* p) { '+u+'sw(%s, p); '%('*q' if st==2 else 'q')+z+' t->k = '+tail+'; }')
F['00c63028']=[(l,s.replace('int w[3]; };','int w[4]; };')) for l,s in o['00c63028']]
for x in ('00b2811c','00b28c64'):
    for l,s in o[x]:
        for k,d in enumerate(('void* q = p; u32 m = n; if (q) { gs.t -= m; gs.c--; fn_00b2e380(q, m); }','void* q = p; u32 m = n; if (q) { gs.c--; gs.t -= m; fn_00b2e380(q, m); }','rl(p, n);')):
            t=s.replace('if (p) { gs.t -= n; gs.c--; fn_00b2e380(p, n); }',d)
            if k==2: t=t.replace('struct E48 {','static inline void rl(void* q, u32 m) { if (!q) return; gs.c--; gs.t -= m; fn_00b2e380(q, m); }\nstruct E48 {')
            F.setdefault(x,[]).append((l+str(k),t))
W7='extern "C" { int fn_01059308(u32); int fn_01059408(u32); int fn_010591e8(u32); }\n#define TR __asm__ volatile ("tw 31,1,1")\nstruct W { int z; u32 h, g; int y[186]; void* p; u32 n; int x[2]; void* q; u32 m; int w; void st() { if (p) { int r = fn_01059308(h); if (r) TR; r = fn_01059408(h); if (r) TR; fn_010591e8(g); if (r) TR; fn_00b2e380(p, n); %s } } ~W() { if (q) { fn_00b2e380(q, m); q = 0; } } };\nstruct T { u32 n; int z[2]; W* d; };\n'
for a in ('n = 0; p = 0;','p = 0; n = 0;'):
  for b in ('if (t->d) { for (u32 i = 0; i < t->n; i++) { t->d[i].st(); t->d[i].~W(); } fn_00b2e380(t->d, t->n * 784); t->d = 0; }','if (t->d) { for (u32 i = 0; i < t->n; i++) { t->d[i].st(); if (t->d[i].q) { fn_00b2e380(t->d[i].q, t->d[i].m); t->d[i].q = 0; } } fn_00b2e380(t->d, t->n * sizeof(W)); t->d = 0; }'):
    ad('00b2afc8','._Z1fP1T',W7%a+'void f(T* t) { '+b+' }')
for l,s in o['00b645f8']:
    s=s.replace('Bf b; int y[4]; M4 m;','char bb[8]; int y[4]; M4 m;').replace('t->b.','bx->').replace('const char* s0 = o.p->s;','const char* s0 = o.p->s; Bf* bx = (Bf*)t->bb;')
    s=s.replace('void fn_00b64298(void*, void*, const Op&); }','}\n'+nt('void','fn_00b64298','void*, void*, const Op&').replace('"r"(c)','"r"(&c)'))
    F.setdefault('00b645f8',[]).append((l,s)); s2=s.replace('Bf* bx = (Bf*)t->bb;','').replace('bx->','((Bf*)((u32)t + 8))->'); F['00b645f8'].append((l+'x',s2))
if __name__=='__main__': main()
