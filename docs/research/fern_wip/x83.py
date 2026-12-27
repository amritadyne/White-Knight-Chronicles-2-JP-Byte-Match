from alt2 import R
import re
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
R('00d8d5c4',[('hkBool r = m_24->cr(q, o);',['bool r = m_24->cr(q, o);','const bool r = m_24->cr(q, o);','const hkBool& r = m_24->cr(q, o);','s8 r = m_24->cr(q, o).m_bool;','int r = m_24->cr(q, o).m_bool;']),('return r;',['hkBool z = r; return z;','return hkBool(r);','hkBool z; z.m_bool = r; return z;'])],show=500)
s=open(K%'00c86b80').read(); i=s.index('for (int i = 0; i < x.m_size; i++) {'); j=s.index('fn_00bc8580(d + di, s + si, l',i); print(s[i:j])
L=[]
for p in ('const int p = i ? x[i] - x[i - 1] - al : x[0];','const int p = i == 0 ? x[0] : x[i] - x[i - 1] - al;','int p = x[i]; if (i) p = p - x[i - 1] - al;','int p; if (i) p = x[i] - x[i - 1] - al; else p = x[0];'):
  for e in ('di + p','p + di'):
    for q in ('p + al','al + p'):
      for w in ('e + bl','bl + e'):
        L.append('for (int i = 0; i < x.m_size; i++) { %s fn_00bc8580(d + di, s + si, p); const int e = %s; si += %s; fn_00bc8580(d + e, b.m_data, bl); di = %s; } '%(p,e,q,w))
        L.append('for (int i = 0; i < x.m_size; i++) { %s const int e = %s; fn_00bc8580(d + di, s + si, p); si += %s; fn_00bc8580(d + e, b.m_data, bl); di = %s; } '%(p,e,q,w))
R('00c86b80',[(s[i:j],L)],show=1200)
