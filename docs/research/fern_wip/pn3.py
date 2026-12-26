import pn1
from pn1 import *
import re
F.clear(); a4='00aca4e8'
i=pn1.h.index('static inline u32 xc'); H5=pn1.h[:i]
if 's64 tb()' not in H5: H5+='static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }\n'
H5+='extern "C" { void fn_00ae00d0(u32, M*, s64); static __attribute__((noinline)) void fn_00ac9e08(Q** q, u32 n, void* w, int on) { __asm__("" : : "r"(q), "r"(n), "r"(w), "r"(on)); stub_any(); } }\n'
o6=dict(
 K=['struct Nd { u32 nx; u32 n; u32 mx; int er; Nd(u32 k) : nx(0), n(0), mx(k), er(0) {} };','struct Nd { u32 nx; u32 n; u32 mx; int er; Nd(u32 k) { nx = 0; n = 0; er = 0; mx = k; } };','struct Nd { u32 nx; u32 n; u32 mx; int er; };'],
 I=['M* m = 0; u32 c = 0; Nd w(n);','u32 c = 0; Nd w(n); M* m = 0;','M* m; u32 c; c = 0; Nd w(n); m = 0;','M* m; u32 c; c = 0; m = 0; Nd w(n);','Wt z(n);'],
 E=['s64 e = 0x7fffffffffffffffLL; if (to != 0) e = to;','s64 e = to; if (e == 0) e = 0x7fffffffffffffffLL;','s64 e = to ? to : 0x7fffffffffffffffLL;'],
 L=['while (n > w.n) { if (e <= tb()) break; fn_00ae00d0(c, m, to); }','while (n > w.n && e > tb()) fn_00ae00d0(c, m, to);','while (w.n < n) { if (tb() >= e) break; fn_00ae00d0(c, m, to); }'],
 U=['if (unlikely(n > w.n)) fn_00ac9e08(qs, n, &w, 0);','if (unlikely(w.n < n)) fn_00ac9e08(qs, n, &w, 0);'],
 R=['if (unlikely(w.n != n)) return 0x80010704; return w.er;','return likely(w.n == n) ? w.er : 0x80010704;','if (likely(w.n == n)) return w.er; return 0x80010704;','int r = 0x80010704; if (likely(w.n == n)) r = w.er; return r;'],
 P=['if (unlikely(qs == 0)) return 0x8001070a; if (unlikely(n == 1)) { if (unlikely(*qs == 0)) return 0x8001070a; if (dn(*qs)) return er(*qs); }','if (unlikely(qs == 0) || (unlikely(n == 1) && unlikely(*qs == 0))) return 0x8001070a; if (unlikely(n == 1) && dn(*qs)) return er(*qs);'],
 D=['return ld(&q->st) != 0;'],
 G=['if (q->e212) return q->e212; return q->e68;','int r = q->e212; if (r == 0) r = q->e68; return r;','return q->e212 ? q->e212 : q->e68;'],
 M=['M* k = m; fn_00adfe40(k);','fn_00adfe40(m); M* k = m;','M* const k = m; fn_00adfe40(k);'])
B6=H5+'@K struct Wt { M* m; u32 c; Nd w; Wt(u32 n) : c(0), w(n) { m = 0; } };\nstatic inline bool dn(Q* q) { @D }\nstatic inline int er(Q* q) { @G }\nint f(u32 n, Q** qs, s64 to) { @P @I fn_00aca0c8(&m, &c); @M fn_00ac9e08(qs, n, &w, 1); @E @L @U fn_00adfd88(k); @R }'
def g6(c):
    s=B6
    for k in 'KIPDGMELUR': s=s.replace('@'+k,c[k])
    if c['K'].count('Nd')==1: s=s.replace('Nd(u32 k)','').replace('Nd w(n);','Nd w = { 0, 0, n, 0 };').replace(', w(n)','')
    if 'Wt z' in c['I']: s=re.sub(r'\b(?<!\.)(m|c)\b(?=[,);])',r'z.\1',s[:s.index('int f(')]*0+s[s.index('int f('):]).replace('w.n','z.w.n').replace('w.er','z.w.er').replace('&w','&z.w').replace('&m','&z.m').replace('&c','&z.c') and s[:s.index('int f(')]+re.sub(r'(?<![\w.])(m|c|w)\b(?=[,);.])',r'z.\1',s[s.index('int f('):])
    return s
if __name__=='__main__': desc(a4,o6,g6,90)
