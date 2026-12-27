from alt2 import R
import re,itertools
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
for a in ('00c8f930','00c90108','00c90708','00c90408'):
    s=open(K%a).read()
    m=re.search(r'while \(k > h\) \{ int c = k - h;.*?k -= c; \}',s); w=m.group(0)
    if a=='00c8f930': print(w)
    b=w[w.index('{')+1:-1]
    L=[]
    for x in (b,b.replace('Fe* a[4]; ',''),b.replace('Fe* a[4]; ','void* a[4]; ').replace('(void**)a','a')):
        pre='' if x!=b.replace('Fe* a[4]; ','') else 'Fe* a[4]; '
        for f in ('if (k > h) { do {%s} while (h < k); }','while (h < k) {%s}','for (; h < k; ) {%s}','while (1) { if (k <= h) break; %s}'):
            for y in (x,x.replace('k -= c;','k = k - c;'),x.replace('int c = k - h; if (c > 4) c = 4;','const int c = k - h > 4 ? 4 : k - h;'),x.replace('int c = k - h; if (c > 4) c = 4;','int c = 4; if (k - h <= 4) c = k - h;')):
                L.append(pre+f%y)
    for q in L[:]:
        if 'void* a[4]' in q: continue
    al=[]
    for q in L: al.append(q); 
    G=re.search(r'void fr\(void\*\* p, int n, int sz, Cl cl\);',s).group(0)
    R(a,[(w,al)])
