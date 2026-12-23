from mab import *; F.clear()
from mam import main
C('00b135b4','P1Hiiiii1Z',*['struct Z { int a; }; struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual %s v3(int, int, int, int, int, Z*); }; struct H { V* o; };\n%s f(H* h, int a, int b, int c, int d, int e, Z z) { %sh->o->v3(a, b, c, d, e, &z); }'%(r,r,q) for r,q in (('void',''),('int','return ')) ])
F['00b135b4']+= [(k+'i',s.replace('Z z)','int z)').replace(', Z*)',', int*)').replace('iiiii1Z','iiiiii')) for k,s in F['00b135b4']]
SUB='struct Sb { int n; int y[2]; unsigned long long* p[1]; }; struct T { int x[4]; Sb s; int y[176]; int k; int w[3]; u32 c; };\n'
C('00b29f58','P1Tj',*[SUB+'%svoid f(T* t, u32 v) { if (t->s.y[0] - 1 <= t->c) %s %s }'%('',TRAP,b) for b in ('unsigned long long* p = t->s.p[t->k] + t->c++; *p = (v & ~7) | 6;','t->s.p[t->k][t->c++] = (v & ~7) | 6;','u32 i = t->c; t->c = i + 1; t->s.p[t->k][i] = (v & ~7) | 6;')])
FI='struct E { int k; int a, b; }; struct T { int x[%d]; u32 n; int z; E* d; };\nE* f(T* t, int k) { %s }'
for a,o in (('00b5cbfc',4),('00b5cc58',5)):
  C(a,'P1Ti',*[FI%(o,b) for b in ('for (u32 i = 0; i < t->n; i++) if (t->d[i].k == k) return &t->d[i]; return 0;','E* e = t->d; for (u32 i = 0; i < t->n; i++, e++) if (e->k == k) return e; return 0;','for (u32 i = 0; i < t->n; i++) { E* e = &t->d[i]; if (e->k == k) return e; } return 0;')])
HP='struct Pk { short a, b; %s c; }; struct O { int x[3]; int cur; int y; int beg; bool b; }; struct H { O* o; };\nextern "C" Pk* fn_00c62684(H*, int);\n'
def pk(v,g='%s'):
    r=[]
    for ty in ('int','void*'):
      for o in (['p->a = %d;'%v,'p->b = 0;','p->c = 0;'],['p->c = 0;','p->a = %d;'%v,'p->b = 0;'],['p->c = 0;','p->b = 0;','p->a = %d;'%v]):
        for e in ('O* o = h->o; o->cur = o->beg + 16; o->b = false;','O* o = h->o; o->b = false; o->cur = o->beg + 16;','h->o->cur = h->o->beg + 16; h->o->b = false;'):
          r.append(HP%ty+'void f(H* h, int, H* q) { %s }'%(g%('Pk* p = fn_00c62684(h, 16); '+' '.join(o)+' '+e)))
    return r
C('00b02d1c','P1HiS0_',*pk(4)); C('00b031c0','P1HiS0_',*pk(21)); C('00b02ddc','P1HiS0_',*[s.replace('H* q','Pk* q').replace('int cur','int cur') for s in pk(4,'if (q->c != 0) { %s }')])
F['00b02ddc']=[(k,s.replace('iS0_','iP2Pk')) for k,s in F['00b02ddc']]
C('00b457c8','P1T',*['extern "C" void* fn_00bc8580(void*, const void*, u32) throw();\nstruct A { int x[22]; }; struct T { int x[30]; A s; char y[13792]; int n; int w; A a[4]; };\nvoid f(T* t) { %s }'%b for b in ('int n = t->n; fn_00bc8580(&t->a[n], &t->s, 88); t->n = n + 1;','t->a[t->n++] = t->s;','t->a[t->n] = t->s; t->n++;','int n = t->n; t->a[n] = t->s; t->n = n + 1;')])
C('00b411b0','P1T',*['struct A { int x[30]; }; struct T { A s; char y[13884]; int n; char w[352]; A a[4]; };\nvoid f(T* t) { %s }'%b for b in ('t->a[t->n++] = t->s;','t->a[t->n] = t->s; t->n++;','int n = t->n; t->a[n] = t->s; t->n = n + 1;')])
M='extern "C" void* fn_00bc8580(void*, const void*, u32) throw();\n'
C('00b64a38','P1T',*[M+'struct V { char* d; int n; }; struct T { int x[4]; V a, b; };\nvoid f(T* t) { %s }'%b for b in ('V* q = &t->b; V* p = &t->a; if (q->n == p->n) fn_00bc8580(q->d, p->d, q->n * 48 & ~15);','if (t->b.n == t->a.n) fn_00bc8580(t->b.d, t->a.d, (t->b.n * 48) & ~15);')],*[M+'struct V { char* d; int n; void cp(const V& o) { if (n == o.n) fn_00bc8580(d, o.d, %s); } }; struct T { int x[4]; V a, b; };\nvoid f(T* t) { t->b.cp(t->a); }'%q for q in ('(n * 48) & ~15','((u32)n * 48) & ~15')])
C('00b60c30','P1TPvj',*[M+'struct T { int x[4]; int a16; char y[30]; u16 n; int z[5]; int a72; };\nvoid f(T* t, void* d, u32 n) { %s }'%b for b in ('u32 m = t->n; if (m > n) m = n; fn_00bc8580(d, (char*)t + t->a72 + t->a16, m * 48 & ~15);','fn_00bc8580(d, (char*)t + t->a72 + t->a16, (t->n > n ? n : t->n) * 48 & ~15);','u32 m = t->n > n ? n : t->n; fn_00bc8580(d, (char*)t + t->a72 + t->a16, m * 48 & ~15);')])
C('00b2d46c','P1TP1Ej',*['struct T; struct E { char x[76]; };\nextern "C" { static __attribute__((noinline)) int fn_00b2d138(%s) { __asm__ volatile ("" : : %s : "memory"); return 0; } }\nvoid f(T* t, E* e, u32 n) { for (u32 i = 0; i < n; i++) fn_00b2d138(%s); }'%q for q in (('E* a','"r"(a)','e + i'),('E* a','"r"(a)','&e[i]'),('E* a','"r"(a)','e++'))])
if __name__=='__main__': main()
