exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
HS=[]
RS=['struct Rg { u16 a0, b0, c0, a6, b6, c6; s16 v[32]; };\n']
MA=[('''#define GM(t,k) (((u64)(t)->c##k << 32 | (t)->a##k) | ((t)->b##k << 16))
#define OM(t,k,m) { s64 z = ((u64)(t)->c##k << 32 | (t)->a##k) | ((t)->b##k << 16 | (m)); (t)->a##k = z; (t)->b##k = z >> 16; (t)->c##k = z >> 32; }
'''),('''#define GM(t,k) (((u64)((u16*)t)[k/2+2] << 32 | ((u16*)t)[k/2]) | (((u16*)t)[k/2+1] << 16))
#define OM(t,k,m) { u16* p = (u16*)t; u16* q0 = p + k/2; u16* q1 = p + k/2 + 1; u16* q2 = p + k/2 + 2; s64 z = ((u64)*q2 << 32 | *q0) | (*q1 << 16 | (m)); *q0 = z; *q1 = z >> 16; *q2 = z >> 32; }
'''),('''#define GM(t,k) (((u64)((u16*)t)[k/2+2] << 32 | ((u16*)t)[k/2]) | (((u16*)t)[k/2+1] << 16))
#define OM(t,k,m) { u16* p = (u16*)t; s64 z = ((u64)p[k/2+2] << 32 | p[k/2]) | (p[k/2+1] << 16 | (m)); p[k/2] = z; p[k/2+1] = z >> 16; p[k/2+2] = z >> 32; }
'''),('''#define GM(t,k) gm((t)->a##k, (t)->b##k, (t)->c##k)
#define OM(t,k,m) om((t)->a##k, (t)->b##k, (t)->c##k, m)
static inline s64 gm(const u16& a, const u16& b, const u16& c) { return ((u64)c << 32 | a) | (b << 16); }
static inline void om(u16& a, u16& b, u16& c, u64 m) { s64 z = ((u64)c << 32 | a) | (b << 16 | m); a = z; b = z >> 16; c = z >> 32; }
'''),('''#define GM(t,k) gm((t)->a##k, (t)->b##k, (t)->c##k)
#define OM(t,k,m) om((t)->a##k, (t)->b##k, (t)->c##k, m)
static inline s64 gm(u16 a, u16 b, u16 c) { return ((u64)c << 32 | a) | (b << 16); }
static inline void om(u16& a, u16& b, u16& c, s64 m) { s64 z = (m | (b << 16)) | ((u64)c << 32 | a); a = z; b = z >> 16; c = z >> 32; }
''')]
O=[]
lk='extern "C" { void fn_00a92520(); void fn_00a91634(); }\n'
for rg in RS:
 for m in MA:
   for q in ('s16* q = (s16*)t + n;',):
    O.append((rg+m+lk,'if ((u32)(n - 6) <= 31) { %s if (((GM(t, 6) >> n) & 1) && *q == x) return; fn_00a92520(); *q = x; OM(t, 6, (u64)1 << n); OM(t, 0, (u64)1 << n); fn_00a91634(); }'%q))
    O.append((rg+m+lk,'if ((u32)(n - 6) <= 31) { u64 o = (u64)1 << n; %s if (((s64)GM(t, 6) >> n & 1) && *q == x) return; fn_00a92520(); *q = x; OM(t, 6, o); OM(t, 0, o); fn_00a91634(); }'%q))
    O.append((rg+m+lk,'if ((u32)(n - 6) <= 31) { %s int b = ((s64)GM(t, 6) >> n) & 1; if (b && *q == x) return; fn_00a92520(); *q = x; OM(t, 6, (u64)1 << n); OM(t, 0, (u64)1 << n); fn_00a91634(); }'%q))
A('00aa6e64','Rg* t, int n, int x','P2Rgii',O,'void',900)
O=[]
for rg in RS:
 for m in MA:
  for lp in ('for (int i = 6; i < 38; i++) if ((k >> i) & 1) ((s16*)d)[i] = ((s16*)q)[i];',):
   for l2 in ('OM(d, 0, GM(q, 0));','s64 k2 = GM(q, 0); OM(d, 0, k2);'):
    O.append((rg+m,'s64 k = GM(q, 6); if (k) { %s OM(d, 6, k); } %s'%(lp,l2)))
A('00aa7214','Rg* d, Rg* q','P2RgS0_',O,'void',900)
