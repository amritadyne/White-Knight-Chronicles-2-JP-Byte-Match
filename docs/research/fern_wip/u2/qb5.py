exec(open(__import__('os').environ['S']+'/u2/qb4.py').read().split("IN='static")[0])
V=[]
LP=re.search(r'for \(u32 i = 0.*?\} ',body)[0]
SG='void f(Fq* q, u32 mem, u32 sz, u32 n, u32 tot) { %s }\n// as ._Z1fP2Fqjjjj 00b34024\n'
# explicit last-end computations
for lp in ('u32 e_ = d; for (u32 i = 0; i < n; i++) { s[i].m_0 = d; s[i].m_4 = 0; s[i].m_8 = 0; d += sz; }','for (u32 i = 0; i != n; i++) { s[i].m_0 = (u32)d; s[i].m_4 = 0; s[i].m_8 = 0; d += sz; }','for (u32 i = n; i != 0; i--) { s->m_0 = d; s->m_4 = 0; s->m_8 = 0; s++; d += sz; }','for (int i = 0; i < (int)n; i++) { s[i].m_0 = (u32)d; s[i].m_4 = 0; s[i].m_8 = 0; d += sz; }'):
  b=body.replace(LP.strip(),lp)
  for v in (b.replace('b->','q->')+' stub_00b32aec(q, n);','u32 c = n; '+b.replace('b->','q->')+' stub_00b32aec(q, c);','Bq* b = q; u32 c = n; '+b+' stub_00b32aec(q, c);'): V.append(h+'\n'+SG%v)
go('00b34024',V,'')
