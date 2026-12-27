exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
import itertools
H='typedef long long s64; struct Mk { u16 a, b, c; }; struct Rs { Mk m_0, m_6; s16 r[32]; }; extern "C" { void fn_00a92520(); void fn_00a91634(); }\n'
def mk():
 out=[]
 for e in ('(*q1 << 16) | ((s64)*q2 << 32) | *q0','((s64)*q2 << 32) | *q0 | (*q1 << 16)','*q0 | ((s64)*q2 << 32) | (*q1 << 16)','(*q1 << 16) | (((s64)*q2 << 32) | *q0)'):
  for sg,d in (('Mk& m','u16 *q0 = &m.a, *q1 = &m.b, *q2 = &m.c; '),('Mk& m','u16 *q0 = (u16*)&m, *q1 = q0 + 1, *q2 = q0 + 2; ')):
   for vv in ('v','GM(m) | v'):
    out.append(H+'static inline s64 GM(%s) { %sreturn %s; } static inline void SM(%s, s64 v) { %s*q0 = v; *q1 = v >> 16; *q2 = v >> 32; } static inline void OM(Mk& m, s64 v) { %s }\n'%(sg,d,e,sg,d,'SM(m, GM(m) | v);' if vv=='v' else d+'s64 t = (%s) | v; *q0 = t; *q1 = t >> 16; *q2 = t >> 32;'%e))
  out.append(H+'static inline s64 g(const u16& a, const u16& b, const u16& c) { return %s; } static inline void s(u16& a, u16& b, u16& c, s64 m) { a = m; b = m >> 16; c = m >> 32; }\n#define GM(m) g((m).a, (m).b, (m).c)\n#define SM(m, v) s((m).a, (m).b, (m).c, v)\nstatic inline void OM(Mk& m, s64 v) { SM(m, GM(m) | v); }\n'%e.replace('*q0','a').replace('*q1','b').replace('*q2','c'))
 return out
HH=mk()
O=[]
for h in HH:
 for b in ('if ((u32)(n - 6) > 31) return; s16* q = &((s16*)p)[n]; if (((int)(GM(p->m_6) >> n) & 1) && *q == v) return; fn_00a92520(); *q = v; OM(p->m_6, 1LL << n); OM(p->m_0, 1LL << n); fn_00a91634();','if ((u32)(n - 6) > 31) return; s16* q = (s16*)((u32)p + n * 2); if (((int)(GM(p->m_6) >> n) & 1) && *q == v) return; fn_00a92520(); *q = v; OM(p->m_6, 1LL << n); OM(p->m_0, 1LL << n); fn_00a91634();'):
  O.append((h,b))
G('00aa6e64','Rs* p, int n, int v','P2Rsii',O,w=900)
LP='for (int i = 6; i < 38; i++) if (%s) ((s16*)d)[i] = ((s16*)q)[i];'
O=[]
for h in HH:
 O.append((h,'s64 k = GM(q->m_6); if (k) { %s OM(d->m_6, k); } OM(d->m_0, GM(q->m_0));'%(LP%'(k >> i) & 1')))
 O.append((h,'s64 k = GM(q->m_6); if (k) { %s OM(d->m_6, k); } k = GM(q->m_0); OM(d->m_0, k);'%(LP%'(int)(k >> i) & 1')))
G('00aa7214','Rs* d, Rs* q','P2RsS0_',O,w=900)
O=[]
for h in HH:
 O.append((h,'s64 k = GM(q->m_0); if (!k) return; s64 j = GM(q->m_6); %s OM(d->m_0, k); OM(d->m_6, j);'%(LP%'((k >> i) & 1) && ((j >> i) & 1)')))
 O.append((h,'s64 k = GM(q->m_0); if (k) { s64 j = GM(q->m_6); %s OM(d->m_0, k); OM(d->m_6, j); }'%(LP%'((int)(k >> i) & 1) && ((int)(j >> i) & 1)')))
G('00aa733c','Rs* d, Rs* q','P2RsS0_',O,w=900)
O=[]
for h in HH:
 for q in ('&((s16*)p)[n]','(s16*)((u32)p + n * 2)'):
  O.append((h,'if ((u32)(n - 38) <= 23) { if ((u32)(n - 6) > 31) *(%s) = v; return; } '%q+'if ((u32)(n - 6) > 31) return; s16* q = %s; if (((int)(GM(p->m_6) >> n) & 1) && *q == v) return; *q = v; OM(p->m_0, 1LL << n); OM(p->m_6, 1LL << n);'%q))
  O.append((h,'if ((u32)(n - 38) <= 23 && (u32)(n - 6) > 31) { *(%s) = v; return; } '%q+'if ((u32)(n - 6) > 31) return; s16* q = %s; if (((int)(GM(p->m_6) >> n) & 1) && *q == v) return; *q = v; OM(p->m_0, 1LL << n); OM(p->m_6, 1LL << n);'%q))
G('00a83318','Rs* p, int n, int v','P2Rsii',O,w=900)
