from alt2 import R
import re,itertools
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
f0='inline void fu(int r, void* p, Cl cl) { const int sz = m_176[r]; const int t = m_36; if (t == 0) { m_4->de(p, sz, cl); return; } @F int k = l.m_4; const int h = t / 2; while (k > h) { @N Fe* a[4]; for (int i = 0; i < c; i++) a[i] = l.get(); k -= c; m_4->fr((void**)a, c, sz, cl); } @P }'
f1=[]
for F in ('Fl& l = m_40[r];','Fl* q = m_40 + r; Fl& l = *q;'):
  for N in ('int c = k - h; if (c > 4) c = 4;','const int c = k - h <= 4 ? k - h : 4;','const int c = k - h > 4 ? 4 : k - h;'):
    for P in ('l.put(p);','m_40[r].put(p);'):
        f1.append(f0.replace('@F',F).replace('@N',N).replace('@P',P))
f1+=[x.replace('const int t = m_36;','').replace('t == 0','m_36 == 0').replace('t / 2','m_36 / 2') for x in f1]
z=open(K%'00c90108').read(); dx0=re.search(r'inline void dx\(.*?(?=void dc\()',z).group(0)
for a in ('00c90108','00c8f930','00c90708','00c90408'):
    s=open(K%a).read()
    f=re.search(r'inline void fu\(int r, void\* p, Cl cl\) \{.*?put\(p\); \}',s).group(0)
    dx=re.search(r'inline void dx\(.*?(?=void dc\()',s).group(0)
    fr=re.search(r'virtual void fr\(void\*\* p, .*?\);',s).group(0)
    s2=s.replace(fr,'virtual void fr(void** p, int n, int sz, Cl cl);').replace(f,'@F').replace(dx,'@X')
    R(a,[(s,[s2.replace('@F',x).replace('@X',d) for x in f1 for d in (dx,dx0)])])
