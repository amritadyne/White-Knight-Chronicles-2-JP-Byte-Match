import mn1; from mn1 import SC,E,CO
from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
import itertools as it
At='struct At { VV int v; int inc() { fn_0105b108(gm + 8); ++v; fn_0105b068(gm + 8); return v; } };\nstruct T { int v; At rc; };\n'
C('00b2df78','P1T',*[E.replace('lbl_LK','lbl_0155044c')+At.replace('VV',v)+'%s f(T* t) { %s }'%b for v in ('volatile','') for b in (('void','t->rc.inc();'),('u32','return t->rc.inc();'),('long','return (u32)t->rc.inc();'))])
for a,k in (('00b7e050','int x[112]; A* a[2]; int k;'),('00b7df9c','int x[115]; A* a[2]; int k;')):
 er='{ fn_00c6b7a8(fn_00c61740(co, "[mx] (error) temporary buffer overflow")); return -1; }'
 C(a,'P1TjjPj',*[CO.replace('lbl_CO','lbl_01552ac0')+'struct R { u32 lo; int y; u32 n; }; struct A { R* r; u32 cur; %s }; struct T { %s };\nint f(T* t, u32 n, u32 al, u32* o) { %s }'%(m,k,b) for m in ('bool g(u32 n, u32 al, u32* p) { u32 q = (cur + al - 1) & -al; cur = n + q; *p = q; return cur - r->lo <= r->n; }',) for b in [
 'A* a = t->a[t->k]; u32 p = (a->cur + al - 1) & -al; u32 e = %s; u32 lo = a->r->lo; a->cur = e; if (e - lo > a->r->n) %s if (p == 0) return -1; *o = p; return 0;'%(s,er) for s in ('n + p','p + n')]+['A* a = t->a[t->k]; u32 p = (a->cur + al - 1) & -al; %s if (a->cur - a->r->lo > a->r->n) %s if (p == 0) return -1; *o = p; return 0;'%(s,er) for s in ('n += p; a->cur = n;','a->cur = n + p;')]+['A* a = t->a[t->k]; R* r = a->r; u32 p = (a->cur + al - 1) & -al; n += p; %s if (n - lo > r->n) %s if (p == 0) return -1; *o = p; return 0;'%(s,er) for s in ('u32 lo = r->lo; a->cur = n;','a->cur = n; u32 lo = r->lo;')]])
P=[]
for ty in ('u8','bool'):
 for vv in ('volatile ',''):
  P.append(SC+'extern "C" int fn_00b5a280(void*, void*, void*, void*); extern void* gc __asm__("lbl_01550c04");\nstruct T { int x[8]; u32 m; int y; u32 c; %s%s b; };\nvoid f(T* t, void* a, void* b, void* c) { sc4(t->m, 0, 102); while (t->b) sc4(t->c, 0, 107); sc3(t->m, 104); sc4(t->m, 0, 102); fn_00b5a280(gc, a, b, c); sc3(t->m, 104); }'%(vv,ty))
C('00aeccfc','P1TPvS1_S1_',*P)
DT='extern "C" int fn_0105b1c8(void*); extern "C" int fn_0105af48(void*);\nstruct Mx { char x[24]; bool b; ~Mx() { if (b) { fn_0105b1c8(this); b = false; } } }; struct Sc { u32 h; bool b; ~Sc() { if (b) { sc3(h, 91); b = false; } } }; struct Cx { bool b; int x[1]; ~Cx() { if (b) { fn_0105af48(x); b = false; } } };\n'
DT2=DT.replace('~Mx()','void cl()').replace('~Sc()','void cl()').replace('~Cx()','void cl()')
pp=lambda l:list(it.permutations(l))
C('00b386f0','P1T',*[SC+DT+'struct T { int a, b, c; %s ~T() { %s } };\nvoid f(T* t) { t->~T(); }'%('Mx m0; Sc s;' if 0 else 'Sc s; int z; Mx m;',b) for b in ('a = 0; b = 0;','b = 0; a = 0;')],*[SC+DT2+'struct T { int a, b, c; Sc s; int z; Mx m; };\nvoid f(T* t) { %s }'%b for b in ('Sc* s = &t->s; t->a = 0; t->b = 0; s->cl(); Mx* m = &t->m; m->cl();','Sc* s = &t->s; t->b = 0; t->a = 0; s->cl(); (&t->m)->cl();')])
C('00b38774','P1T',*[SC+DT+'struct T { int a, b, c; Sc s; int z; Mx m; ~T() { %s } };\nvoid f(T* t) { t->~T(); }'%' '.join(b) for b in pp(('a = 0;','b = 0;','c = 0;'))],*[SC+DT2+'struct T { int a, b, c; Sc s; int z; Mx m; };\nvoid f(T* t) { Mx* m = &t->m; %s m->cl(); t->s.cl(); }'%' '.join(b) for b in pp(('t->a = 0;','t->b = 0;','t->c = 0;'))])
C('00b38640','P1T',SC+DT+'struct T { int a[4]; Mx m; int z; Mx n; int w; Cx c; };\nvoid f(T* t) { t->~T(); }',SC+DT2+'struct T { int a[4]; Mx m; int z; Mx n; int w; Cx c; };\nvoid f(T* t) { t->c.cl(); t->n.cl(); t->m.cl(); }')
C('00b0dfb4','P1Ti',*[CO.replace('lbl_CO','lbl_01552ac0')+'struct T { int x[3]; const char* s; };\nvoid f(T* t, int n) { %s }'%b for b in ('if (n <= 64) { int i = 0; while (i < n) { i++; fn_00c61740(co, "  "); } } fn_00c61740(co, "texProj "); fn_00c6b7a8(fn_00c61740(co, t->s));','if (n <= 64 && n > 0) { int i = 0; do { fn_00c61740(co, "  "); i++; } while (i != n); } fn_00c61740(co, "texProj "); fn_00c6b7a8(fn_00c61740(co, t->s));')],*[CO.replace('lbl_CO','lbl_01552ac0')+'struct Os { char x[8]; }; static inline void ind(int n) { if (n > 64) return; for (int i = 0; i < n; i++) fn_00c61740(co, "  "); }\nstruct T { int x[3]; const char* s; };\nvoid f(T* t, int n) { ind(n); fn_00c61740(co, "texProj "); fn_00c6b7a8(fn_00c61740(co, t->s)); }'])
F['00b60c94']=[(k,s.replace('\nint f(','\nlong long f(').replace('int k; int x[2]; int p, q;','int k; int x[2]; int p, q;')) for k,s in O['00b60c94']]
C('00b60c94','P1Tj',*['extern "C" int fn_00bcdc70(const void*, const char*, u32);\nstruct T { u16 a, b; u16 v; u16 c; u32 n; int k; int x[2]; int p, q; };\n%s f(T* t, u32 n) { %s }'%(r,b) for r in ('long long','int') for b in ('%s r = -8; if (((u32)t & 15) == 0) { r = -4; int c = fn_00bcdc70(t, "msk", 4); if (c == 0) { r = -9; if (t->v > 175) { r = -7; if (t->n <= n) { r = -9; t->p = c; t->q = c; if (t->k == 1) r = t->n; } } } } return r;'%r,)])
if __name__=='__main__': main()
