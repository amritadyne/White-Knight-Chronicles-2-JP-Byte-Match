exec(open(__import__('os').environ['S']+'/u2/qd5.py').read().split("for a in ('00b5ce1c'")[0])
for a in ('00b5c6a8','00b5c5f8'):
  s=src(a); V=[]; m='u32 n = h->m_20; for (; n; n--, e++) {'; assert m in s
  for x in ('for (u32 i = 0; i < h->m_20; i++, e++) {','int n = h->m_20; for (; n; n--, e++) {','int n = h->m_20; while (n--) { En* e_ = e++; En* e = e_;','u32 n = h->m_20; for (u32 i = 0; i < n; i++, e++) {','int n = h->m_20; for (int i = 0; i < n; i++, e++) {','u32 n = h->m_20; for (u32 i = 0; i != n; ++i, ++e) {','int n = h->m_20; for (; n > 0; n--, e++) {','u32 n = h->m_20; En* z = e + n; for (; e != z; e++) {','for (u32 i = 0; i != h->m_20; i++, e++) {','int n = h->m_20; for (int i = 0; i != n; i++, e++) {','for (int i = h->m_20; i; i--, e++) {','s64 n = h->m_20; for (; n; n--, e++) {','for (u32 i = 0; i < (u32)h->m_20; i++) { En* e_ = e + i; En* e = e_;','u32 n = h->m_20; for (u32 i = 0; i < n; i++) { En* e_ = e + i; En* e = e_;','u32 n = h->m_20; for (u32 i = 0; i != n; i++) { En* e_ = e + i; En* e = e_;'):
    if 'En* e = e_' in x: 
      z=s.replace(m,x.replace('En* e = e_;','').replace('En* e_ = ','En* g = ')); q=z.index(x.split('{')[0]); z=z[:q]+z[q:].replace('e->t','g->t')
      V.append(z)
    else: V.append(s.replace(m,x))
  r,D=bat.score(a,V,fl=['-O2']); print(r); tr(a,V+[s],400)
