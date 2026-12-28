from il4 import *
b=open(S+'/hp/il4.cpp').read(); init('00cc5700',b); sz=re.search(r'  void sz\(int k\) \{.*?n = k; \} \};\n',b,re.S).group(0)
c1='{ A3* const nd = d; for (int i = 0; i < o; i++) new (nd + i) A3(od[i]); }'; d1='for (int i = 0; i < o; i++) od[i].~A3();'; g1='for (int i = o; i < k; i++) new (&d[i]) A3;'
for x in (c1,d1,g1): assert x in sz
CC=[c1,'cn(d, od, o);','{ A3* const nd = d; for (int i = 0; o > i; i++) new (nd + i) A3(od[i]); }','{ A3* const nd = d; int i = 0; while (i < o) { new (nd + i) A3(od[i]); ++i; } }','{ A3* const nd = d; for (int i = 0; i != o; i++) new (nd + i) A3(od[i]); }','{ A3* const nd = d; const u32 m = o; for (int i = 0; i < (int)m; i++) new (nd + i) A3(od[i]); }']
DD=[d1,'ds(od, o);','ds(od, n);','for (int i = 0; i < n; i++) od[i].~A3();','for (int i = 0; o > i; i++) od[i].~A3();','{ const int m = n; for (int i = 0; i < m; i++) od[i].~A3(); }','for (int i = o; i > 0; i--) od[o - i].~A3();','{ A3* p = od; for (int i = 0; i < o; i++, p++) p->~A3(); }','for (int i = 0; i - o < 0; i++) od[i].~A3();','if (o >= 1) for (int i = 0; i < o; i++) od[i].~A3();','for (long i = 0; (int)i < o; i++) od[i].~A3();']
GG=[g1,'{ A3* const p = d; for (int i = o; i < k; i++) new (p + i) A3; }','{ A3* const p = d; const int m = k - o; for (int i = 0; i < m; i++) new (p + o + i) A3; }','{ A3* const p = d + o; const int m = k - o; for (int i = 0; i < m; i++) new (p + i) A3; }','ns(d + o, k - o);','ns(d, o, k);','{ A3* const p = d; for (int i = 0; i < k - o; i++) new (&p[o + i]) A3; }']
ex='static void cn(A3* a, const A3* s, int k) { for (int i = 0; i < k; i++) new (a + i) A3(s[i]); } static void ds(A3* a, int k) { for (int i = 0; i < k; i++) a[i].~A3(); } static void ns(A3* a, int k) { for (int i = 0; i < k; i++) new (a + i) A3; } static void ns(A3* a, int j, int k) { for (int i = j; i < k; i++) new (a + i) A3; } '
b=b.replace(sz,'/*SZ*/\n'); i=b.index('/*SZ*/')
pre=b[:i]; pre=re.sub(r'  static void cn\(.*?\} \}? ?(?=void rx)','  ',pre) if 'static void cn(' in pre else pre
b=pre+ex+sz+b[i+7:]
if __name__=='__main__':
  s=cds('00cc5700',b,[('c',c1,CC[1:]),('d',d1,DD[1:]),('g',g1,GG[1:]),('no','n = o; ',['','n = o; int o3 = o; '])],secs=95,out='hp/il5'); show(s,w=150); raw(s,n=0,m=20)
