import itertools
src=open(__import__('os').environ['S']+'/u2/ra2.py').read(); exec(src[:src.index("V=[]\nAD=")])
AD=['f3(t, t->m_64, t->m_16)','f4(t, t->m_16, t->m_64)','((char*)t->m_64 + (u32)t + t->m_16)','f3((void*)t->m_64, (u32)t, t->m_16)']
V=[]
for a in AD:
 for w in ('fe','fd','ff','fg'):
  for rt in ('int','u16','u32'):
   hh=h+'static inline %s one(const Tm* t, int id) { int n = t->m_50; return %s((const int*)%s, n, id); }\n'%(rt,w,a)
   for idt in ('const int*','const u32*'):
    for lp in ('for (u32 i = 0; i != c; i++) o[i] = one(t, ids[i]);','for (u32 i = 0; i < c; i++) o[i] = one(t, ids[i]);','for (int i = 0; i < (int)c; i++) o[i] = one(t, ids[i]);','for (u32 i = 0; i != c; i++, ids++, o++) *o = one(t, *ids);','for (u32 i = 0; i != c; ++i) { u16 r = one(t, ids[i]); o[i] = r; }','if (c) { u32 i = 0; do { *o++ = one(t, *ids++); } while (++i != c); }'):
     V.append(hh+'void f(const Tm* t, %s ids, u16* o, u32 c) { %s }\n// as ._Z1fPK2TmPK%sPtj 00b60d44\n'%(idt,lp,'i' if 'int' in idt else 'j'))
go('00b60d44',V)
