exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
HS=[]
gt={'g1':'static inline s64 gm(const F3* t) { const u16* p = (const u16*)t; const u16* q = p + 1; const u16* r = p + 2; return ((u64)*r << 32 | *p) | (*q << 16); }\n',
'g2':'static inline s64 gm(const F3* t) { return ((u64)t->c << 32 | t->a) | (t->b << 16); }\n'}
om={'o1':'static inline void om(F3* t, u64 m) { u16* p = (u16*)t; u16* q = p + 1; u16* r = p + 2; s64 v = ((u64)*r << 32 | *p) | (*q << 16 | m); p[0] = v; p[1] = v >> 16; p[2] = v >> 32; }\n',
'o2':'static inline void om(F3* t, u64 m) { s64 v = ((u64)t->c << 32 | t->a) | (t->b << 16 | m); t->a = v; t->b = v >> 16; t->c = v >> 32; }\n',
'o3':'static inline void om(F3* t, u64 m) { u16* p = &t->a; u16* q = &t->b; u16* r = &t->c; s64 v = ((u64)*r << 32 | *p) | (*q << 16 | m); *p = v; *q = v >> 16; *r = v >> 32; }\n'}
rg='struct F3 { u16 a, b, c; };\nstruct Rg { F3 m_0; F3 m_6; s16 m_12[32]; };\n'
O=[]
lk='extern "C" { void fn_00a92520(); void fn_00a91634(); }\n'
for g in gt.values():
 for o in om.values():
  for q in ('s16* q = (s16*)t + n;','s16* q = &((s16*)t)[n];'):
   for k in (0,1):
    O.append((rg+g+o+lk,('if ((u32)(n - 6) <= 31) { %s if (((gm(&t->m_6) >> n) & 1) && *q == x) return; fn_00a92520(); *q = x; om(&t->m_6, (u64)1 << n); om(&t->m_0, (u64)1 << n); fn_00a91634(); }' if k else 'if ((u32)(n - 6) <= 31) { %s if (!((gm(&t->m_6) >> n) & 1) || *q != x) { fn_00a92520(); *q = x; om(&t->m_6, (u64)1 << n); om(&t->m_0, (u64)1 << n); fn_00a91634(); } }')%q))
A('00aa6e64','Rg* t, int n, int x','P2Rgii',O,'void',900)
O=[]
for g in gt.values():
 for o in om.values():
  for lp in ('for (int i = 6; i < 38; i++) if ((k >> i) & 1) ((s16*)d)[i] = ((s16*)q)[i];',):
   for l2 in ('om(&d->m_0, gm(&q->m_0));','s64 k2 = gm(&q->m_0); om(&d->m_0, k2);'):
    O.append((rg+g+o,'s64 k = gm(&q->m_6); if (k) { %s om(&d->m_6, k); } %s'%(lp,l2)))
A('00aa7214','Rg* d, Rg* q','P2RgS0_',O,'void',900)
h='struct Pt { int a, b; }; struct Gg { int z[11]; int m_44; Pt m_48[81]; int m_696; }; extern Gg g_01538b14_; struct Vo { char z[17]; s8 m_17; char y[14]; s16 m_32, y2, m_36, y3, m_40, m_42; char x[16]; Rg m_60; };\nextern "C" void fn_00aa6e64(Rg*, int, int);\n'
O=[]
for g in gt.values():
 for o in om.values():
   for c in ('Rg* t = &v->m_60; if (k) fn_00aa6e64(t, 8, x); else st(t, 8, x);','if (k) fn_00aa6e64(&v->m_60, 8, x); else st(&v->m_60, 8, x);'):
    for lk in ('if (g_01538b14_.m_696) x = v->m_17 >= 0 ? x : 0;','if (g_01538b14_.m_696 && v->m_17 < 0) x = 0;'):
     O.append((rg+g+o+'static inline void st(Rg* t, int n, int x) { s16* q = (s16*)t + n; if (((gm(&t->m_6) >> n) & 1) && *q == x) return; *q = x; om(&t->m_0, (u64)1 << n); om(&t->m_6, (u64)1 << n); }\n'+h,'int x = (((v->m_36 * g_01538b14_.m_44 >> 12) * g_01538b14_.m_48[v->m_32].b >> 12) * (v->m_42 * v->m_40 >> 7)) >> 12; %s %s'%(lk,c)))
A('00a9db64','Vo* v, int k','P2Voi',O,'void',1500)
