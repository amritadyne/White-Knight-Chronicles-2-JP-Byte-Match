from hv1 import *; from oclimb import *; import gmk,itertools
s=open(S+'/best/00ca0ad0.cpp').read(); s=s if 'wkc2.h' in s else '#include "wkc2.h"\n'+s; init('00ca0ad0',s)
D='char bs[512]; int k; int h; const char* s; int len; int rem; int hr; char* b;'; I='k = 512; h = 512 / es; s = (const char*)d; len = es * n; rem = len % 512; hr = rem / es; b = bs;'; assert D+' '+I in s
J=[]
uses=[('fn_00c86d2c(b, s, k)','fn_00c86d2c(bs, s, k)'),('{ char* p = (char*)b;','{ char* p = bs;'),('m_w->write(b, k)','m_w->write(bs, k)')]
W=[('if (len < 512) { h = hr; k = rem; }','if (len < 512) { k = rem; h = hr; }'),('if (len < 512) { h = hr; k = rem; }','if (len < k) { h = hr; k = rem; }'),('if (len < 512) { h = hr; k = rem; }','if (k > len) { h = hr; k = rem; }'),('if (len < 512) { h = hr; k = rem; }','if (len < 512) { k = len; h = len / es; }'),('while (len > 0) {','while (len > 0) {'),('if (len < 512) { h = hr; k = rem; }','if (len < 512) { h = len / es; k = len; }')]
X=[('s += k; len -= k;','len -= k; s += k;'),('s += k; len -= k;','s += k; len -= k;')]
for r in range(4):
  for c in itertools.combinations(uses,r):
    for w in W:
      for x in X:
        u=s
        for a,b in c: u=u.replace(a,b)
        u=u.replace(*w).replace(*x)
        for ii in (I,I.replace('512 / es','k / es').replace('% 512','% k'),'k = 512; s = (const char*)d; len = es * n; h = 512 / es; rem = len % 512; hr = rem / es; b = bs;','b = bs; k = 512; h = 512 / es; s = (const char*)d; len = es * n; rem = len % 512; hr = rem / es;','s = (const char*)d; len = es * n; k = 512; h = 512 / es; b = bs; rem = len % 512; hr = rem / es;'):
          J.append((u.replace(I,ii),(len(c),[uses.index(z) for z in c],W.index(w),X.index(x),ii[:14])))
print(len(J)); R=ev(J,out='hp/jq1',top=4); o=sorted(R,key=lambda r:(r[1],r[0])); print(o[:6])
