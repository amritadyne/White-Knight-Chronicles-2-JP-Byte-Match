import j9; from j9 import *
import re
o=dict(F); o8=dict(j8.F) ; F.clear()
for l,s in o['00b2446c']:
    for k,(a,b) in enumerate((('stub_X* x = new stub_X;',' x->~stub_X(); fn_00bc8190(x);'),('void* v = fn_00bc8b30(3784); stub_X* x = (stub_X*)v; fn_00bcaa70(x);',' fn_00bcaaa0(x); fn_00bc8190(x);'))):
        t=s.replace('stub_X* x = new stub_X;',a).replace(' delete x;',b).replace('void fn_00bcaa90','void fn_00bcaa70(stub_X*); void fn_00bcaaa0(stub_X*); void fn_00bcaa90')
        for j,z in enumerate(('B(u32 m) : n(m), p(m ? (char*)fn_00b2e4dc(m, 16) : 0) {}','B(u32 m) : n(m), p(0) { if (m) p = (char*)fn_00b2e4dc(m, 16); }','B(u32 m) { char* q = 0; if (m) q = (char*)fn_00b2e4dc(m, 16); p = q; n = m; }')):
            t2=t.replace('B(u32 m) : n(m), p(m ? (char*)fn_00b2e4dc(m, 16) : 0) {}',z)
            F.setdefault('00b2446c',[]).append((l+str(k)+str(j),t2))
            F['00b2446c'].append((l+str(k)+str(j)+'c',t2.replace('struct B { u32 n; char* p;','struct B { char* p; u32 n;')))
Al2='''struct S8 : stub_C { int z; };
struct Bs { u32 n; char* p; %s ~Bs() {} static char* dup(const char* s, Bs& b) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; b.n = m; fn_00bc87a0(q, s); return q; } };
'''
for i,c in enumerate(('Bs(const char* s) : n(0) { p = dup(s, *this); }','Bs(const char* s) : n(0), p(dup(s, *this)) {}')):
  for j,(l1,l2) in enumerate((('struct L1 : S8, Bs { L1(const char* s) : Bs(s) {} virtual ~L1() {} };',''),('struct L1 : S8 { Bs b; L1(const char* s) : b(s) {} virtual ~L1() {} };',''),('struct L0 : S8 { virtual ~L0() {} };\nstruct L1 : L0 { Bs b; L1(const char* s) : b(s) {} virtual ~L1() {} };',''),('struct L1 : S8 { Bs b; L1(const char* s) : b(s) {} };',''),('struct L1 : S8 { virtual ~L1() {} };','q'),('struct L1 : S8 { };','q'))):
   for h,ab in enumerate(('','n = 0; d = 0; cap = 0;')):
    cl='struct K : L1 { u8 k; Ar<Op> a; %s K(const char* s, u8 x) : L1(s), k(x) {} virtual ~K(); };'%NW
    if l2: cl=cl.replace('{ u8 k;','{ Bs b; u8 k;').replace(': L1(s),',': b(s),')
    P0=PF
    if ab: P0=PF.replace('Ar() : cap(0), n(0), d(0) {}','Ar() { d = 0; n = 0; cap = 0; }')
    ad('00b256b8','._Z1fP1TPKch',Al2%c+l1+'\n'+cl+'\nstruct LL { u32 cap, n; void* d; };\nextern "C" void fn_00c78418(LL*, const Op&);\nstruct T { int z[4]; LL l; };\nu32 f(T* t, const char* s, u8 x) { LL& l = t->l; fn_00c78418(&l, Op((Rx*)new K(s, x))); return l.n - 1; }',p=P0)
KK='struct E { int a, b, c, d; %s };\nstruct K { int z[15]; };\nextern "C" { extern struct Kt2 { int z; K k[32]; } gk; int fn_00b31d50(K*); int fn_00b31d7c(K*, E*, u32, int); }\nint f(u32 i, E* o, int mx) { if (i > 31) __asm__ volatile ("tw 31,1,1"); K* k = &gk.k[i]; u32 n = fn_00b31d50(k) + 16; %s }'
for e in ('','E(const E& q) : a(q.a), b(q.b), c(q.c), d(q.d) {}'):
  for b in ('E* b = (E*)fn_00b2e4dc(n * sizeof(E), 16); int m = fn_00b31d7c(k, b, n, 0); int j = 0; for (; j < m; j++) { if (j == mx) break; o[j] = b[j]; } fn_00b2e380(b, n * sizeof(E)); return j;','E* b = (E*)fn_00b2e4dc(n * sizeof(E), 16); int m = fn_00b31d7c(k, b, n, 0); E* p = b; for (int j = 0; j < m; j++) { if (j == mx) { fn_00b2e380(b, n * sizeof(E)); return j; } *o++ = *p++; } fn_00b2e380(b, n * sizeof(E)); return m;','E* b = (E*)fn_00b2e4dc(n * sizeof(E), 16); int m = fn_00b31d7c(k, b, n, 0); for (int j = 0; j < m; j++) { if (j == mx) { fn_00b2e380(b, n * sizeof(E)); return j; } o[j] = b[j]; } fn_00b2e380(b, n * sizeof(E)); return m;','Pn<E> v; v.p = (E*)fn_00b2e4dc(n * sizeof(E), 16); v.n = n; int m = fn_00b31d7c(k, v.p, n, 0); for (int j = 0; j < m; j++) { if (j == mx) return j; o[j] = v.p[j]; } return m;'):
    ad('00b2e890','._Z1fjP1Ei',KK%(e,b))
if __name__=='__main__': main()
