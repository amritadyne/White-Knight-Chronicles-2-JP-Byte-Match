exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='struct Hs { u32 m_0; u32 m_4; u16 (*m_8)[2]; };\n'+stub('void','stub_00a4516c','Hs**')
IN=['static inline int tst(const u8* p, u32 b) { return p[b / 8] & (1 << (b % 8)); }\n',
'static inline int tst(const u8* p, u32 b) { return *p & (1 << b); }\n','static inline bool tst(const u8* p, u32 b) { return (*p & (1 << b)) != 0; }\n']
y='if (c >= t->m_4) o[k] = 0xffff; else o[k] = t->m_8[c][0]; k++;'
for q in IN[1:]+['']:
 for kd in ('u32 k = 0; ','u32 k; k = 0; ','u16 k = 0; '):
  for nl in ('int m = 1 << b; if (p[i] & m)','if (tst(&p[i], b))','u32 m = 1 << b; if (p[i] & m)','if ((u8)(1 << b) & p[i])','int v = p[i]; if (v & (1 << b))','int v = p[i]; int m = 1 << b; v &= m; if (v)','if (int v = p[i] & (1 << b))'):
   if 'tst' in nl and not q or (q and 'tst' not in nl): continue
   for cd in ('u16 c = s + i * 8 + b; ',''):
    b='for (int b = 0; b < 8; b++) { %s%s { %s%s } }'%(cd,nl,'' if cd else 'u16 c = s + i * 8 + b; ',y)
    O.append((h+q,'if (!p) return; if (!t) stub_00a4516c(&t); if (t->m_0 && t->m_4 > s) { %s for (u32 i = 0; i < n; i++) { %s } *cnt = (u16)k; } else { *o = 0xffff; *cnt = 1; }'%(kd,b)))
A('00a457f0','const u8* p, u32 n, u32 s, u16* o, u32* cnt, Hs* t','PKhjjPtPjP2Hs',O,'void',1000)
