exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
HS=[]
gt={}; om={}
for ty in ('const u16&','u16 const*'):
 r=ty[-1]=='&'; D='' if r else '*'
 for i,e in enumerate(('((u64)Dc << 32 | Da) | (Db << 16)','((u64)Dc << 32 | Da) | (s64)(Db << 16)')):
  gt[ty+str(i)]='static inline s64 g_(%s a, %s b, %s c) { return %s; }\nstatic inline s64 gm(F3& t) { return g_(%s); }\n'%(ty,ty,ty,e.replace('D',D),'t.a, t.b, t.c' if r else '&t.a, &t.b, &t.c')
 ty=ty.replace('const','').strip()
 for i,e in enumerate(('((u64)Dc << 32 | Da) | (Db << 16 | m)','m | (((u64)Dc << 32 | Da) | (Db << 16))')):
  om[ty+str(i)]='static inline void o_(%s a, %s b, %s c, u64 m) { s64 v = %s; Da = v; Db = v >> 16; Dc = v >> 32; }\nstatic inline void om(F3& t, u64 m) { o_(%s, m); }\n'.replace('D',D)%(ty,ty,ty,e.replace('D',D),'t.a, t.b, t.c' if r else '&t.a, &t.b, &t.c')
rg='struct F3 { u16 a, b, c; };\nstruct Rg { F3 m_0; F3 m_6; s16 m_12[32]; };\n'
O=[]
lk='extern "C" { void fn_00a92520(); void fn_00a91634(); }\n'
for g in gt.values():
 for o in om.values():
  for q in ('s16* q = (s16*)t + n;','s16* q = &((s16*)t)[n];'):
   for k in (0,1):
    O.append((rg+g+o+lk,('if ((u32)(n - 6) <= 31) { %s if (((gm(t->m_6) >> n) & 1) && *q == x) return; fn_00a92520(); *q = x; om(t->m_6, (u64)1 << n); om(t->m_0, (u64)1 << n); fn_00a91634(); }' if k else 'if ((u32)(n - 6) <= 31) { %s if (!((gm(t->m_6) >> n) & 1) || *q != x) { fn_00a92520(); *q = x; om(t->m_6, (u64)1 << n); om(t->m_0, (u64)1 << n); fn_00a91634(); } }')%q))
A('00aa6e64','Rg* t, int n, int x','P2Rgii',O,'void',900)
O=[]
for g in gt.values():
 for o in om.values():
  for lp in ('for (int i = 6; i < 38; i++) if ((k >> i) & 1) ((s16*)d)[i] = ((s16*)q)[i];',):
   for l2 in ('om(d->m_0, gm(q->m_0));','s64 k2 = gm(q->m_0); om(d->m_0, k2);'):
    O.append((rg+g+o,'s64 k = gm(q->m_6); if (k) { %s om(d->m_6, k); } %s'%(lp,l2)))
A('00aa7214','Rg* d, Rg* q','P2RgS0_',O,'void',900)
h='struct Pt { int a, b; }; struct Gg { int z[11]; int m_44; Pt m_48[81]; int m_696; }; extern Gg g_01538b14_; struct Vo { char z[17]; s8 m_17; char y[14]; s16 m_32, y2, m_36, y3, m_40, m_42; char x[16]; Rg m_60; };\nextern "C" void fn_00aa6e64(Rg*, int, int);\n'
O=[]
for g in gt.values():
 for o in om.values():
   for c in ('Rg* t = &v->m_60; if (k) fn_00aa6e64(t, 8, x); else st(t, 8, x);','if (k) fn_00aa6e64(&v->m_60, 8, x); else st(&v->m_60, 8, x);'):
    for lk in ('if (g_01538b14_.m_696) x = v->m_17 >= 0 ? x : 0;','if (g_01538b14_.m_696 && v->m_17 < 0) x = 0;'):
     O.append((rg+g+o+'static inline void st(Rg* t, int n, int x) { s16* q = (s16*)t + n; if (((gm(t->m_6) >> n) & 1) && *q == x) return; *q = x; om(t->m_0, (u64)1 << n); om(t->m_6, (u64)1 << n); }\n'+h,'int x = (((v->m_36 * g_01538b14_.m_44 >> 12) * g_01538b14_.m_48[v->m_32].b >> 12) * (v->m_42 * v->m_40 >> 7)) >> 12; %s %s'%(lk,c)))
A('00a9db64','Vo* v, int k','P2Voi',O,'void',1500)
