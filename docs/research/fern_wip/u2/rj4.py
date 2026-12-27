s0=open(__import__('os').environ['S']+'/u2/rj3.py').read(); a=s0.index(" for lp in ("); b=s0.index("  for co in ("); 
s0=s0[:a]+''' for lp in ('Bk* p = h->m_24; for (; p && p->m_36 && n < k; p = p->m_36) { if (mx && mx <= t) break; Bk* b = p->m_36; CO }',
 'for (Bk* p = h->m_24; p && p->m_36 && n < k && (!mx || mx > t); p = p->m_36) { Bk* b = p->m_36; CO }',
 'Bk* p = h->m_24; while (p && p->m_36 && n < k && !(mx && mx <= t)) { Bk* b = p->m_36; CO p = p->m_36; }',
 'for (Bk* p = h->m_24; p != 0; p = p->m_36) { if (p->m_36 == 0) break; if (n >= k) break; if (mx != 0 && mx <= t) break; Bk* b = p->m_36; CO }',
 'for (Bk* p = h->m_24; p != 0; p = p->m_36) { if (p->m_36 == 0) return n; if (n >= k) return n; if (mx != 0 && t >= mx) return n; Bk* b = p->m_36; CO }',
 'for (Bk* p = h->m_24; p->m_36 && n < k; p = p->m_36) { if (mx && mx <= t) break; Bk* b = p->m_36; CO if (!p->m_36) break; }'):
'''+s0[b:]
s0=s0.replace("try2(A,V,1300)","V+=[v.replace('u32 n = 0, t = 0;','u32 t = 0, n = 0;') for v in V]\ntry2(A,V,1300)")
exec(s0)
