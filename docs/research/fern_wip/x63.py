exec(open('/tmp/claude-0/s/551377546439/scratchpad/x62.py').read().split("pre='static")[0])
fs=[f0,f0.replace('const int t = m_36; if (t == 0)','if (m_36 == 0)').replace('t / 2','m_36 / 2')]
fs+=[x.replace('if (t == 0)','if (t != 0)') for x in ()]
W='inline void dx(void* p, int n, Cl cl) { if (p) { %s } } '
B=[]
for rd in ('const int r = rw(n); ',):
  for c in ('if (m_40[r].m_4 >= m_36) fu(r, p, cl); else m_40[r].put(p);','if (m_40[r].m_4 < m_36) m_40[r].put(p); else fu(r, p, cl);','if (m_40[r].m_4 >= m_36) { fu(r, p, cl); return; } m_40[r].put(p);','if (m_40[r].m_4 < m_36) { m_40[r].put(p); return; } fu(r, p, cl);','Fl& l = m_40[r]; if (l.m_4 >= m_36) fu(r, p, cl); else l.put(p);','Fl& l = m_40[r]; if (l.m_4 < m_36) l.put(p); else fu(r, p, cl);'):
    B.append(W%('if (n <= 8192) { '+rd+c+' } else { m_4->de(p, n, cl); }'))
    if 'return' in c and c.endswith('cl);'): pass
    B.append(W%('if (n <= 8192) { '+rd+c+' return; } m_4->de(p, n, cl);'))
    B.append(W%('if (n > 8192) { m_4->de(p, n, cl); } else { '+rd+c+' }'))
for a in sys.argv[1:]:
    s=open(K%a).read()
    f=re.search(r'inline void fu\(int r, void\* p, Cl cl\) \{.*?put\(p\); \}',s).group(0)
    dx=re.search(r'inline void dx\(.*?(?=void dc\()',s).group(0)
    fr=re.search(r'virtual void fr\(void\*\* p, .*?\);',s).group(0)
    s2=s.replace(fr,'virtual void fr(void** p, int n, int sz, Cl cl);').replace(f,'@F').replace(dx,'@X')
    R(a,[(s,[s2.replace('@F',x).replace('@X',d) for d in B for x in fs])])
