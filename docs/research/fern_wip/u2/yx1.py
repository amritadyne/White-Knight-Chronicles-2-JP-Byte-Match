exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
IN='struct F3 { u16 a, b, c; };\nstatic inline void sb(F3* t, int n) { u16* p = (u16*)t; u16* q = p + 1; u16* r = p + 2; s64 v = ((u64)*r << 32 | *p) | (*q << 16 | (u64)1 << n); p[0] = v; p[1] = v >> 16; p[2] = v >> 32; }\nstatic inline int tb(F3* t, int n) { return (((u64)t->c << 32 | t->b << 16 | t->a) >> n) & 1; }\n'
IN2=IN.replace('int n) { return (((u64)t->c << 32 | t->b << 16 | t->a) >> n) & 1; }','int n) { return (t->a >> n) & 1; }').replace('static inline int','static inline u32')
h='struct Pt { int a, b; }; struct Gg { int z[11]; int m_44; Pt m_48[81]; int m_696; }; extern Gg g_01538b14_; struct Vo { char z[17]; s8 m_17; char y[14]; s16 m_32, y2, m_36, y3, m_40, m_42; char x[16]; F3 m_60, m_66; int m_72; s16 m_76; };\n'
for q in (IN,IN2):
 for st in (stub('void','stub_00aa6e64','F3*, int, int'),):
  for lk in ('if (g_01538b14_.m_696) x = v->m_17 >= 0 ? x : 0;','if (g_01538b14_.m_696 && v->m_17 < 0) x = 0;','if (g_01538b14_.m_696) if (v->m_17 < 0) x = 0;'):
   for c in ('if (k) { stub_00aa6e64(&v->m_60, 8, x); } else { if (tb(&v->m_66, 8) && v->m_76 == x) return; v->m_76 = x; sb(&v->m_60, 8); sb(&v->m_66, 8); }','if (k) stub_00aa6e64(&v->m_60, 8, x); else if (!tb(&v->m_66, 8) || v->m_76 != x) { v->m_76 = x; sb(&v->m_60, 8); sb(&v->m_66, 8); }'):
    O.append((q+h+st,'int x = (((v->m_36 * g_01538b14_.m_44 >> 12) * g_01538b14_.m_48[v->m_32].b >> 12) * (v->m_42 * v->m_40 >> 7)) >> 12; %s %s'%(lk,c)))
A('00a9db64','Vo* v, int k','P2Voi',O,'void',1100)
