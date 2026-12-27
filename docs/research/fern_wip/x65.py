from alt2 import R
import re,itertools,sys,collections
import bat
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
z=open('/tmp/claude-0/s/551377546439/scratchpad/hkok/00c90708.cpp').read()
f0=re.search(r'inline void fu\(int r, void\* p, Cl cl\) \{.*?put\(p\); \}',z).group(0)
dx0=re.search(r'inline void dx\(.*?(?=void dc\()',z).group(0)
opt=[('const int sz = m_176[r]; const int t = m_36;',['const int t = m_36; const int sz = m_176[r];']),
 ('const int t = m_36; if (t == 0)',['if (m_36 == 0)']),
 ('Fl& l = m_40[r]; int k = l.m_4; const int h = t / 2;',['Fl& l = m_40[r]; const int h = t / 2; int k = l.m_4;','Fl& l = m_40[r]; int k = l.m_4; int h = t; h /= 2;']),
 ('int c = k - h; if (c > 4) c = 4;',['int c = mn(k - h, 4);','const int d = k - h; int c = d; if (c > 4) c = 4;']),
 ('for (int i = 0; i < c; i++) a[i] = l.get(); k -= c;',['for (int i = 0; i < c; i++) a[i] = l.get(); k = k - c;','{ int i; for (i = 0; i < c; ++i) a[i] = l.get(); } k -= c;']),
 ('m_4->fr((void**)a, c, sz, cl);',['me()->fr((void**)a, c, sz, cl);','frb((void**)a, c, sz, cl);']),
 ('l.put(p);',['m_40[r].put(p);'])]
fs=[]
for c in itertools.product(*[[o]+n for o,n in opt]):
    g=f0
    for (o,_),n in zip(opt,c): g=g.replace(o,n)
    if 'const int t' not in g: g=g.replace('t / 2','m_36 / 2').replace('h = t;','h = m_36;')
    fs.append(g)
ds=[dx0,dx0.replace('rw(n);','rw2(n);'),dx0.replace('const int r = rw(n);','int r; if (n <= 544) r = m_244[(n + 15) >> 4]; else r = m_280[(n - 1) >> 10];'),dx0.replace('if (p) {','void* q = p; if (q) {').replace('de(p,','de(q,').replace('fu(r, p','fu(r, q').replace('put(p)','put(q)')]
pre='inline int rw2(int n) const { int r; if (n <= 544) r = m_244[(n + 15) >> 4]; else r = m_280[(n - 1) >> 10]; return r; } static inline int mn(int a, int b) { return a < b ? a : b; } inline Me* me() { return m_4; } inline void frb(void** q, int c, int sz, Cl cl) { m_4->fr(q, c, sz, cl); } '
print(len(fs))
for a in sys.argv[1:]:
    s=open(K%a).read()
    f=re.search(r'inline void fu\(int r, void\* p, Cl cl\) \{.*?put\(p\); \}',s).group(0)
    dx=re.search(r'inline void dx\(.*?(?=void dc\()',s).group(0)
    fr=re.search(r'virtual void fr\(void\*\* p, .*?\);',s).group(0)
    me=re.search(r'(\w+)\* m_4;',s[s.index('struct Tm'):]).group(1)
    s2=s.replace(fr,'virtual void fr(void** p, int n, int sz, Cl cl);').replace(f,'@F').replace(dx,'@X')
    out=[s2.replace('@F',pre.replace('Me*',me+'*')+x).replace('@X',d) for d in ds for x in fs]
    for i in range(0,len(out),240): R(a,[(s,out[i:i+240])])
