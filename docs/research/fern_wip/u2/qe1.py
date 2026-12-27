exec(open(__import__('os').environ['S']+'/u2/qd5.py').read().split("for a in ('00b5ce1c'")[0])
for a in ('00b5c6a8','00b5c5f8'):
  s=src(a); V=[]; m=re.search(r'(\w+ n = h->m_20; )?(for|while) \([^{]*\{(?= u16| switch)',s)[0]; i=s.index(m); 
  body=s[i+len(m):s.index(' return r; }')].rstrip(); assert body.endswith('}'); body=body[:-1]
  for ty in ('u32','int'):
   for x in ('%s n = h->m_20; if (n) do { BB e++; } while (--n);'%ty,'%s i = 0; if (h->m_20) do { BB e++; i++; } while (i != h->m_20);'%ty,'%s n = h->m_20; if (n) { %s i = 0; do { BB e++; } while (++i < n); }'%(ty,ty),'%s n = h->m_20; %s i = 0; while (i < n) { BB e++; i++; }'%(ty,ty),'%s n = h->m_20; if (n == 0) return r; do { BB e++; } while (--n);'%ty,'u16 n = h->m_20; for (%s i = 0; i < n; i++, e++) { BB }'%ty,'u16 n = h->m_20; for (%s i = n; i; i--, e++) { BB }'%ty,'u16 n = h->m_20; if (n) for (%s i = n; i; i--, e++) { BB }'%ty,'u16 n = h->m_20; for (; n; n--, e++) { BB }','u16 n = h->m_20; while (n--) { BB e++; }','u16 n = h->m_20; for (u16 i = 0; i < n; i++, e++) { BB }','u16 n = h->m_20; for (u16 i = 0; i != n; i++, e++) { BB }'):
    V.append(s[:i]+x.replace('BB',body)+' return r; }'+s[s.index(' return r; }')+13:])
  r,D=bat.score(a,V,fl=['-O2']); print(r); tr(a,V+[s],600)
