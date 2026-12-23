import hz3; from hz3 import *
z=dict(F['00b16bcc'])['e0']; F.clear()
B0q=Q2['r']; assert B0q in z
T={'a':lambda t:t.replace('q.p = sw2(p, n);','u8* w = sw2(p, n); q.p = w;').replace('q.p = swn(p, n, z, c);','{ u8* w = swn(p, n, z, c); q.p = w; }'),
'b':lambda t:t.replace('q.p = sw2(p, n);','q.st(sw2(p, n));').replace('q.p = swn(p, n, z, c);','q.st(swn(p, n, z, c));').replace(B0q,'struct Bq { u8* p; Bq() : p(0) {} void st(u8* x) { if (p) fn_00bc8190(p); p = x; } ~Bq() { if (p) fn_00bc8190(p); } };\n'),
'c':lambda t:t.replace('q.p = sw2(p, n);','q.st(sw2(p, n));').replace('q.p = swn(p, n, z, c);','q.st(swn(p, n, z, c));').replace(B0q,'struct Bq { u8* p; Bq() : p(0) {} void st(u8* x) { if (p != x) { if (p) fn_00bc8190(p); p = x; } } ~Bq() { if (p) fn_00bc8190(p); } };\n'),
'd':lambda t:t.replace('q.p = sw2(p, n);','q = Bq(sw2(p, n));').replace('q.p = swn(p, n, z, c);','q = Bq(swn(p, n, z, c));').replace(B0q,'struct Bq { u8* p; Bq() : p(0) {} Bq(u8* x) : p(x) {} Bq(Bq& o) : p(o.p) { o.p = 0; } struct Rf { u8* p; }; operator Rf() { Rf r; r.p = p; p = 0; return r; } Bq(Rf r) : p(r.p) {} Bq& operator=(Rf r) { if (p != r.p) { if (p) fn_00bc8190(p); p = r.p; } return *this; } ~Bq() { if (p) fn_00bc8190(p); } };\n'),
'e':lambda t:t,
'f':lambda t:t.replace('static inline u8* sw2(const u8* s, u32 n) { u8* d =','static inline void sw2(const u8* s, u32 n, u8*& o) { u8* d =').replace('d[i * 2 + 1] = s[i * 2]; } return d; }','d[i * 2 + 1] = s[i * 2]; } o = d; }').replace('q.p = sw2(p, n);','sw2(p, n, q.p);').replace('static inline u8* swn(const u8* s, u32 n, const u32* z, u32 c) {','static inline void swn(const u8* s, u32 n, const u32* z, u32 c, u8*& o) {').replace('} } return r; }','} } o = r; }').replace('q.p = swn(p, n, z, c);','swn(p, n, z, c, q.p);')}
WNN={'x':lambda t:t,'y':lambda t:t.replace(WN['b'].replace('int c)','u32 c)').replace('for (int i','for (u32 i'),'static inline u8* swn(const u8* s, u32 n, const u32* z, u32 c) { u8* r = (u8*)fn_00bc8b30(n); u32 t = 0; for (u32 i = 0; i < c; i++) t += z[i]; n /= t; u8* d = r; for (u32 j = 0; j < n; j++) { for (u32 i = 0; i < c; i++) { u32 l = z[i]; for (u32 k = 0; k < l; k++) d[k] = s[l - 1 - k]; s += l; d += l; } } return r; }\n')}
OD={'0':None,'1':'u32 ty = 0, f4 = 0, kt = 0, vt = 0, f6 = 0;'}
for k,f in T.items():
  for w,g in WNN.items():
    A_('00b16bcc',k+w,f(g(z)))
if __name__=='__main__': main()
