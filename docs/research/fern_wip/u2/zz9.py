exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='struct Th { int z; Th* m_4; volatile int m_8; char y[6]; s16 m_18; char x[3]; u8 m_23; int w; int m_28; int m_32; }; struct Gg { int z[2]; Th* m_8; }; extern "C" { extern Gg g_01534a84_[]; Th* fn_00a799c0(int, const char*); }\n'+stub('void','stub_00a92520','')+stub('void','stub_00a91634','')
IN=['static inline int ov(int a, int e, int lo, int hi) { if (lo <= a && a < hi) return 1; if (a <= lo && lo < e) return 1; return 0; }\n',
'static inline int ov(int a, int e, int lo, int hi) { return (lo <= a && a < hi) || (a <= lo && lo < e); }\n',
'static inline bool ov(int a, int e, int lo, int hi) { return (lo <= a && hi > a) || (lo >= a && e > lo); }\n',
'static inline int ov(int a, int e, int lo, int hi) { if (a >= lo && a < hi) return 1; else if (lo >= a && lo < e) return 1; else return 0; }\n',
'static inline int ov(const Th* t, const Th* q) { int a = q->m_28, e = a + q->m_32, lo = t->m_28, hi = lo + t->m_32; return (lo <= a && a < hi) || (a <= lo && lo < e); }\n']
for q in IN:
 cl='ov(q->m_28, q->m_28 + q->m_32, lo, hi)' if 'const' not in q else 'ov(t, q)'
 for l in ('for (Th* q = g_01534a84_->m_8; q->m_8 >= 0; q = q->m_4) { if (t != q && t->m_18 != q->m_8 && %s && q->m_23) { r = 0; goto dn; } }','for (Th* q = g_01534a84_->m_8; q->m_8 >= 0; q = q->m_4) { if (t == q) continue; if (t->m_18 == q->m_8) continue; if (%s && q->m_23) { r = 0; goto dn; } }','for (Th* q = g_01534a84_->m_8; q->m_8 >= 0; q = q->m_4) { if (t == q) continue; if (t->m_18 != q->m_8) { if (%s) { if (q->m_23) { r = 0; goto dn; } } } }'):
  for b in ('int r = 0; Th* t = fn_00a799c0(k, "PollUsing"); if (t) { ','Th* t = fn_00a799c0(k, "PollUsing"); int r = 0; if (!t) return r; { ','Th* t = fn_00a799c0(k, "PollUsing"); if (!t) return 0; int r; { '):
   O.append((h+q,b+'int lo = t->m_28, hi = lo + t->m_32; stub_00a92520(); %s t->m_23 = 1; r = 1; dn: stub_00a91634(); } return r;'%(l%cl)))
A('00a7a020','int k','i',O,'int',1100)
