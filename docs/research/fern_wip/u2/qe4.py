exec(open(__import__('os').environ['S']+'/u2/qd5.py').read().split("for a in ('00b5ce1c'")[0])
for a in ('00b5c6a8','00b5c5f8'):
  s=src(a); V=[]; m=re.search(r'(\w+ n = h->m_20; )?(for|while) \([^{]*\{(?= u16| switch)',s)[0]
  HT=['struct Hh { char z[20]; u32 m_20 : 16, m_22 : 16; int y[2]; };','struct Hh { char z[20]; u32 m_20 : 16; u16 m_22; int y[2]; };','struct Hh { char z[20]; int m_20 : 16; u16 m_22; int y[2]; };','struct Hh { char z[20]; s16 m_20; u16 m_22; int y[2]; };','struct Hh { char z[20]; wchar_t m_20; u16 m_22; int y[2]; };','struct Hh { char z[20]; volatile u16 m_20; u16 m_22; int y[2]; };','struct Hh { char z[20]; volatile u16 m_20, m_22; int y[2]; };']
  for ht in HT:
   for x in (m,'u32 n = h->m_20; for (; n; n--, e++) {','int n = h->m_20; for (; n; n--, e++) {','for (u32 i = 0; i < h->m_20; i++, e++) {','u32 n = h->m_20; for (u32 i = 0; i < n; i++, e++) {'):
    V.append(re.sub(r'struct Hh \{[^}]*\};',ht,s).replace(m,x))
  for x in ('u32 n = h->m_20 + 0u; u32 k = n; for (; k; k--, e++) {','for (u32 n = *(const u16*)((char*)h + 20); n; n--, e++) {','unsigned n; __asm__("" : "=r"(n) : "0"((u32)h->m_20)); for (; n; n--, e++) {'): V.append(s.replace(m,x))
  r,D=bat.score(a,V,fl=['-O2']); print(r); tr(a,V+[s],600)
