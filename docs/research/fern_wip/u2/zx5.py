exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='struct Hs { u32 m_0; u32 m_4; u16 (*m_8)[2]; };\n'+stub('void','stub_00a4516c','Hs**')
for iT in ('u16','u32'):
  for lp in ('for (u32 i = 0; i < n; i++)','for (int i = 0; i != n; i++)'):
   for bt in ('p[i] & (1 << b)','p[i] & (1u << b)','(1 << b) & p[i]'):
    for bT in ('int','u32'):
     for x in ('u16 c = s + i * 8 + b; X','X'):
      y='if (c >= t->m_4) o[k] = 0xffff; else o[k] = t->m_8[c][0]; k++;'
      b=('for (%s b = 0; b < 8; b++) { u16 c = s + i * 8 + b; if (%s) { %s } }'%(bT,bt,y)) if x[0]=='u' else ('for (%s b = 0; b < 8; b++) if (%s) { u16 c = s + i * 8 + b; %s }'%(bT,bt,y))
      O.append((h,'if (!p) return; if (!t) stub_00a4516c(&t); if (t->m_0 && t->m_4 > s) { %s k = 0; %s { %s } *cnt = k; } else { *o = 0xffff; *cnt = 1; }'%(iT,lp,b)))
A('00a457f0','const u8* p, u32 n, u32 s, u16* o, u32* cnt, Hs* t','PKhjjPtPjP2Hs',O,'void',1200)
