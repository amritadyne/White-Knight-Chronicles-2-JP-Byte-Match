from alt2 import R
import re,itertools
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
for a in ('00c8f930','00c90108','00c90708','00c90408'):
    s=open(K%a).read()
    f=re.search(r'inline void fu\(int r, void\* p, Cl cl\) \{.*?l\.put\(p\); \}',s).group(0)
    if a=='00c8f930': print(f)
    lp='{ int c = k - h; if (c > 4) c = 4; @D for (int i = 0; i < c; i++) a[i] = l.get(); m_4->fr((void**)a, c, @S, cl); k -= c; }'
    V=[]
    for sz in ('const int sz = m_176[r]; ',''):
      S='sz' if sz else 'm_176[r]'
      for hd in ('if (m_36 == 0) { m_4->de(p, @S, cl); return; } ','const int q = m_36; if (q == 0) { m_4->de(p, @S, cl); return; } '):
        for o in ('Fl& l = m_40[r]; int k = l.m_4; const int h = m_36 / 2; ','Fl& l = m_40[r]; int k; int h; k = l.m_4; h = m_36 / 2; ','Fl& l = m_40[r]; const int k0 = l.m_4; const int h = m_36 / 2; int k = k0; '):
          for D,D2 in (('','Fe* a[4];'),('Fe* a[4]; ','')):
            for w in ('while (k > h) ','while (h < k) '):
              V.append(('inline void fu(int r, void* p, Cl cl) { '+sz+hd+o+D+w+lp+' l.put(p); }').replace('@S',S).replace('@D',D2))
    R(a,[(f,V)])
