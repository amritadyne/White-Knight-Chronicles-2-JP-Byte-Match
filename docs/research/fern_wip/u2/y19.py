exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
H='typedef long long s64; struct Mk { u16 a, b, c; }; struct Rs { Mk m_0, m_6; s16 r[32]; }; extern "C" { void fn_00a92520(); void fn_00a91634(); }\n'
G1='static inline s64 g(const u16& a, const u16& b, const u16& c) { return (b << 16) | ((s64)c << 32) | a; } static inline void s(u16& a, u16& b, u16& c, s64 m) { a = m; b = m >> 16; c = m >> 32; }\n#define GM(m) g((m).a, (m).b, (m).c)\n#define SM(m, v) s((m).a, (m).b, (m).c, v)\n'
G2='static inline s64 GM(Mk& m) { u16 *q0 = &m.a, *q1 = &m.b, *q2 = &m.c; return (*q1 << 16) | ((s64)*q2 << 32) | *q0; } static inline void SM(Mk& m, s64 v) { u16 *q0 = &m.a, *q1 = &m.b, *q2 = &m.c; *q0 = v; *q1 = v >> 16; *q2 = v >> 32; }\n'
O=[]
IN='static inline void sb(Mk& m, int n) { SM(m, GM(m) | (1LL << n)); }\n'
HH=[H+G1+IN,H+G2+IN]
W=['((s16*)p)[n]','*(s16*)((u32)p + n * 2)']
for h in HH:
 for w in W:
  for sg in ('((GM(p->m_6) >> n) & 1)',):
   O.append((h,'if ((u32)(n - 6) > 31) return; if (!%s || %s != v) { fn_00a92520(); %s = v; sb(p->m_6, n); sb(p->m_0, n); fn_00a91634(); }'%(sg,w,w)))
   O.append((h,'if ((u32)(n - 6) > 31) return; if (%s && %s == v) return; fn_00a92520(); %s = v; sb(p->m_6, n); sb(p->m_0, n); fn_00a91634();'%(sg,w,w)))
   O.append((h,'if ((u32)(n - 6) > 31) return; s16* q = &%s; if (%s && *q == v) return; fn_00a92520(); *q = v; sb(p->m_6, n); sb(p->m_0, n); fn_00a91634();'%(w,sg)))
G('00aa6e64','Rs* p, int n, int v','P2Rsii',O,w=900)
O=[]
for h in HH:
 for lp in ('for (int i = 6; i < 38; i++) if ((k >> i) & 1) ((s16*)d)[i] = ((s16*)q)[i];','for (int i = 6; i < 38; i++) if ((k >> i) & 1) *(s16*)((u32)d + i * 2) = *(s16*)((u32)q + i * 2);'):
  O.append((h,'s64 k = GM(q->m_6); if (k) { %s SM(d->m_6, k | GM(d->m_6)); } SM(d->m_0, GM(d->m_0) | GM(q->m_0));'%lp))
  O.append((h,'s64 k = GM(q->m_6); if (k) { %s SM(d->m_6, GM(d->m_6) | k); } SM(d->m_0, GM(q->m_0) | GM(d->m_0));'%lp))
G('00aa7214','Rs* d, Rs* q','P2RsS0_',O,w=900)
O=[]
for h in HH:
 for lp in ('for (int i = 6; i < 38; i++) if (((k >> i) & 1) && ((j >> i) & 1)) ((s16*)d)[i] = ((s16*)q)[i];','for (int i = 6; i < 38; i++) if (((k >> i) & 1) && ((j >> i) & 1)) *(s16*)((u32)d + i * 2) = *(s16*)((u32)q + i * 2);'):
  O.append((h,'s64 k = GM(q->m_0); if (!k) return; s64 j = GM(q->m_6); %s SM(d->m_0, GM(d->m_0) | k); SM(d->m_6, GM(d->m_6) | j);'%lp))
  O.append((h,'s64 k = GM(q->m_0); if (!k) return; s64 j = GM(q->m_6); %s SM(d->m_0, k | GM(d->m_0)); SM(d->m_6, j | GM(d->m_6));'%lp))
G('00aa733c','Rs* d, Rs* q','P2RsS0_',O,w=900)
