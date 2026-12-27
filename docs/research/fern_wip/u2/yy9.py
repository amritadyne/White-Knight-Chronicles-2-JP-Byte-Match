exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
SW='static inline u32 sw(u32 v) { return (v << 24) | ((v & 0xff00) << 8) | ((v >> 8) & 0xff00) | (v >> 24); }\n'
SW2='static inline u32 sw(u32 v) { return (v << 24) | ((v << 8) & 0xff0000) | (v >> 24) | ((v >> 8) & 0xff00); }\n'
h='struct Vh { int z[2]; u8 m_8; u8 y; s8 m_10; char x[21]; int m_32, m_36, m_40; };\n'
for rt in ('s64','int'):
 hh=h+stub(rt,'stub_00aa50d4','Vh*, int')
 for sw in (SW,SW2):
  for fin in ('if (s >= 0 && e >= 0 && e > s) { if (pos < e) return pos; int n = h->m_10; s64 l = e - s; if (n == 0) return s + (pos - s) % l; if (n > 0) { if (e + l * n <= pos) return e + (l * (n + 1) - pos); return s + (pos - s) % l; } return 0; } if (pos > len) return len; return pos;',
   'if (s >= 0 && e >= 0 && e > s) { if (pos >= e) { int n = h->m_10; s64 l = e - s; if (n > 0 && e + l * n <= pos) pos = e + (l * (n + 1) - pos); else pos = s + (pos - s) % l; } } else if (pos > len) pos = len; return pos;',
   'if (s >= 0 && e >= 0 && e > s) { if (pos >= e) { s64 l = e - s; int n = h->m_10; if (n == 0 || e + l * n > pos) pos = (pos - s) % l + s; else pos = e + (l * (n + 1) - pos); } } else if (pos > len) pos = len; return pos;'):
   for md in ('if (h->m_8 == 6) { len = stub_00aa50d4(h, len); if (s >= 0 && s < e) { s = stub_00aa50d4(h, s); e = stub_00aa50d4(h, e); } }',):
    for ini in ('int len = sw(h->m_32); int s = 0; int e = len; if (!(fl & 16)) { s = sw(h->m_36); e = sw(h->m_40); } if (fl & 32) s = e = -1;','int len = sw(h->m_32), s, e; if (fl & 16) { s = 0; e = len; } else { s = sw(h->m_36); e = sw(h->m_40); } if (fl & 32) { s = -1; e = -1; }'):
     O.append((hh+sw,ini+' '+md+' '+fin))
A('00a959b4','Vh* h, s64 pos, int fl','P2Vhli',O,'int',1300)
