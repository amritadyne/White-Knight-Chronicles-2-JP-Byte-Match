from hw1 import *; from cds import *
t=t5.replace('const int k = n >> 2;','const int k = (u32)n >> 2;').replace('struct hkV { V4 q;','struct hkV { V4 q; hkV() {} hkV(const hkV& o) { q = o.q; } void operator=(const hkV& o) { q = o.q; }')
s=cds('00d82aa8',t,[('ini',' : m_0(true), m_1(true), m_2(0), m_4(0), m_8(0), m_10(1), m_12(0), m_16(0) { m_48 = g;',
  [' : %s {%s '%(', '.join(x),y) for x in (['m_0(true)','m_1(true)','m_2(0)','m_4(0)','m_8(0)','m_10(1)','m_12(0)','m_16(0)'],) for y in ('',)]+
  [' { %s m_48 = g;'%p for p in perm(['m_0 = true; m_1 = true;','m_2 = 0;','m_4 = 0;','m_8 = 0; m_10 = 1;','m_12 = 0;','m_16 = 0;'],200)]+
  [' : m_48(g) { %s '%p for p in perm(['m_0 = true; m_1 = true;','m_2 = 0;','m_4 = 0;','m_8 = 0; m_10 = 1;','m_12 = 0;','m_16 = 0;'],200)]),
 ('al','const int by = n * 4; m_20 = (RO**)TM->al(by, 40); m_24 = n; m_30 = true; cw(m_20, e, by);',['const int by = n * 4; '+p+' cw(m_20, e, by);' for p in perm(['m_20 = (RO**)TM->al(by, 40);','m_24 = n;','m_30 = true;'])]+['m_24 = n; m_20 = (RO**)TM->al(n * 4, 40); m_30 = true; cw(m_20, e, n * 4);','m_20 = (RO**)TM->al(n * 4, 40); m_24 = n; m_30 = true; cw(m_20, e, n * 4);','m_20 = (RO**)TM->al(n * 4, 40); cw(m_20, e, n * 4); m_24 = n; m_30 = true;']),
 ('cw','for (int i = 0; i < k; i++) a[i] = b[i];',['for (int i = 0; i < k; ++i) { a[i] = b[i]; }','int i = 0; while (i < k) { a[i] = b[i]; i++; }']),
 ('gz','extern V4 g_gz;',['extern const V4 g_gz;']),
 ('or','vec_or((V4)vec_cmpge(e_, d), g_i[14])',['vec_or(g_i[14], (V4)vec_cmpge(e_, d))','vec_or((V4)vec_cmple(d, e_), g_i[14])'])],secs=90)
raw(s,n=0,m=60)
