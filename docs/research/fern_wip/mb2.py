from mab import *; F.clear()
from mam import main
import mb1; P=mb1.HP; F.clear()
C('00b135b4','P1Hiiiiij',*['struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual %s v3(int, int, int, int, int, u32*); }; struct H { V* o; };\n%s f(H* h, int a, int b, int c, int d, int e, u32 z) { %s }'%(r,r,q) for r in ('u32','void*') for q in ('u32 q = z; return h->o->v3(a, b, c, d, e, &q);','u32 q[4]; q[0] = z; return h->o->v3(a, b, c, d, e, q);','u32 q[2]; q[0] = z; return h->o->v3(a, b, c, d, e, q);')])
SUB='struct Sb { int n; int y[2]; unsigned long long* p[1]; }; struct T { int x[4]; Sb s; int y[176]; int k; int w[3]; u32 c; };\n'
for ty,m in (('unsigned long long','y'),('u32','j'),('int','i')):
 C('00b29f58','P1T'+m,*[SUB+'void f(T* t, %s v) { if (t->s.y[0] - 1 <= t->c) %s %s }'%(ty,TRAP,b) for b in ('u32 i = t->c; t->c = i + 1; t->s.p[t->k][i] = (v & ~7ULL) | 6;','u32 i = t->c; t->c = i + 1; t->s.p[t->k][i] = ((u32)v & ~7) | 6;','u32 i = t->c; t->c = i + 1; t->s.p[t->k][i] = (unsigned long long)((u32)v & 0xfffffff8u) | 6;','u32 i = t->c; t->c = i + 1; unsigned long long z = v; z = (z & 0xfffffff8u) | 6; t->s.p[t->k][i] = z;')])
FI='struct E { int k; int a, b; }; struct T { int x[%d]; u32 n; int z; E* d; };\nu32 f(T* t, int k) { %s }'
for a,o in (('00b5cbfc',4),('00b5cc58',5)):
  C(a,'P1Ti',*[FI%(o,b) for b in ('for (u32 i = 0; i < t->n; i++) if (t->d[i].k == k) return i; return 0;','E* e = t->d; for (u32 i = 0; i < t->n; i++, e++) if (e->k == k) return i; return 0;','u32 r = 0; for (u32 i = 0; i < t->n; i++) if (t->d[i].k == k) { r = i; break; } return r;')])
HP=P.replace('%s c;','struct O* c;').replace('short a, b; struct O* c;','short a, b; O* c;').replace('struct Pk','struct O;\nstruct Pk')
def pk(v,g='%s'):
    r=[]
    for o in (['p->c = 0;','p->a = %d;'%v,'p->b = 0;'],['p->c = 0;','p->b = 0;','p->a = %d;'%v],['p->a = %d;'%v,'p->b = 0;','p->c = 0;']):
        for e in ('O* o = h->o; o->cur = o->beg + 16; o->b = false;','O* o = h->o; o->b = false; o->cur = o->beg + 16;','h->o->cur = h->o->beg + 16; h->o->b = false;','h->o->b = false; h->o->cur = h->o->beg + 16;'):
          for ar in ('int','u32'):
           for rt in ('','R'):
            r.append(HP.replace('fn_00c62684(H*, int)','fn_00c62684(H*, %s)'%ar)+'%s f(H* h, int, H* q) { %s }'%('Pk*' if rt else 'void',g%('Pk* p = fn_00c62684(h, 16); '+' '.join(o)+' '+e+(' return p;' if rt else ''))))
    return r
C('00b02d1c','P1HiS0_',*pk(4)); C('00b031c0','P1HiS0_',*pk(21)); C('00b02ddc','P1HiP2Pk',*[s.replace('H* q','Pk* q') for s in pk(4,'if (q->c != 0) { %s }') if 'return p' not in s])
C('00b457c8','P1T',*['struct A { int x[22]; }; struct T { int x[30]; A s; char y[13792]; int n; int w; A a[4]; } __attribute__((aligned(128)));\nvoid f(T* t) { %s }'%b for b in ('t->a[t->n++] = t->s;','int n = t->n; t->a[n] = t->s; t->n = n + 1;')])
C('00b411b0','P1T',*['struct A { int x[30]; }; struct T { A s; char y[13884]; int n; char w[352]; A a[4]; } __attribute__((aligned(128)));\nvoid f(T* t) { %s }'%b for b in ('t->a[t->n++] = t->s;','int n = t->n; t->a[n] = t->s; t->n = n + 1;')])
M='extern "C" void* fn_00bc8580(void*, const void*, u32) throw();\n'
C('00b64a38','P1T',*[M+'struct V { char* d; %s n; }; struct T { int x[4]; V a, b; };\nvoid f(T* t) { V* q = &t->b; V* p = &t->a; %s }'%(ty,b) for ty in ('int','u32') for b in ('u32 m = q->n * 48 & ~15; if (q->n == p->n) fn_00bc8580(q->d, p->d, m);','if (q->n != p->n) return; fn_00bc8580(q->d, p->d, (q->n * 64 - q->n * 16) & ~15);','u32 a = q->n * 16, b = q->n * 64; if (q->n == p->n) fn_00bc8580(q->d, p->d, (b - a) & ~15);')],*[M+'struct V3 { __attribute__((altivec(vector__))) float a, b, c; }; struct V { V3* d; %s n; }; struct T { int x[4]; V a, b; };\n%svoid f(T* t) { %s }'%(ty,g,b) for ty in ('int','u32') for g,b in (('static inline void cp(V& q, const V& p) { if (q.n == p.n) fn_00bc8580(q.d, p.d, (q.n * sizeof(V3)) & ~15); }\n','cp(t->b, t->a);'),('static inline void cp(void* q, const void* p, u32 n) { fn_00bc8580(q, p, n & ~15); }\n','V& q = t->b; V& p = t->a; if (q.n == p.n) cp(q.d, p.d, q.n * sizeof(V3));'))])
C('00b60c30','P1TPvj',*[M+'%sstruct T { int x[4]; int a16; char y[30]; u16 n; int z[5]; int a72; char* p() { return %s; } };\nvoid f(T* t, void* d, u32 n) { %s }'%('static inline void cp(void* q, const void* p, u32 n) { fn_00bc8580(q, p, n & ~15); }\n',p,b) for p in ('(char*)this + a72 + a16','(char*)((u32)this + a72 + a16)') for b in ('u32 m = t->n; if (m > n) m = n; cp(d, t->p(), m * 48);','u32 m = t->n; if (m > n) m = n; char* p = t->p(); cp(d, p, m * 48);','u32 m = t->n; m = m > n ? n : m; cp(d, t->p(), m * 48);','u32 m = t->n; m = n < m ? n : m; cp(d, t->p(), m * 48);')])
E='struct E { char x[76]; };\nextern "C" { static __attribute__((noinline)) int fn_00b2d138(E* a) { __asm__ volatile ("" : : "r"(a) : "memory"); return 0; } }\n'
C('00b2d46c','PvP1Ej',*[E+'void f(void* t, E* e, u32 n) { %s }'%b for b in ('E* p = e; for (u32 i = 0; i < n; i++) fn_00b2d138(p++);','E* p = e; for (u32 i = 0; i != n; i++) { fn_00b2d138(p); p++; }','for (u32 i = 0; i < n; ++i, ++e) fn_00b2d138(e);','u32 i = 0; E* p = e; while (i < n) { fn_00b2d138(p); ++p; ++i; }','if (n) { u32 i = 0; do { fn_00b2d138(e + i); i++; } while (i < n); }')],*[E.replace('int fn_','void fn_').replace(' return 0;','')+'void f(void* t, E* e, u32 n) { %s }'%b for b in ('E* p = e; for (u32 i = 0; i < n; i++) fn_00b2d138(p++);','for (u32 i = 0; i < n; i++) fn_00b2d138(&e[i]);')])
if __name__=='__main__': main()
