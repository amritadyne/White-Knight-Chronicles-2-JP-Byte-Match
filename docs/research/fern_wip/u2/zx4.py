exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
# 457f0
O=[]
h='struct Hs { u32 m_0; u32 m_4; u16 (*m_8)[2]; };\n'+stub('void','stub_00a4516c','Hs**')
IN='static inline int cv(const Hs* t, u16 c, u16* o) { if (c < t->m_4) *o = t->m_8[c][0]; else *o = 0xffff; }\n'
for iT in ('u16','u32'):
 for ki in ('int','u32'):
  for lp in ('for (int i = 0; i < n; i++) { for (int b = 0; b < 8; b++) { if ((p[i] >> b) & 1) { X } } }','for (int i = 0; i < n; i++) for (int b = 0; b < 8; b++) if (p[i] & (1 << b)) { X }'):
   for x in ('u16 c = s + i * 8 + b; if (c < t->m_4) o[k] = t->m_8[c][0]; else o[k] = 0xffff; k++;','u16 c = s + i * 8 + b; o[k] = c < t->m_4 ? t->m_8[c][0] : 0xffff; k++;','u16 c = s + i * 8 + b; if (c >= t->m_4) o[k] = 0xffff; else o[k] = t->m_8[c][0]; k++;'):
    O.append((h,'if (!p) return; if (!t) stub_00a4516c(&t); if (t->m_0 && t->m_4 > s) { %s k = 0; %s *cnt = k; } else { *o = 0xffff; *cnt = 1; }'%(iT,lp.replace('X',x))))
A('00a457f0','const u8* p, int n, u32 s, u16* o, u32* cnt, Hs* t','PKhijPtPjP2Hs',O,'void',1200)
