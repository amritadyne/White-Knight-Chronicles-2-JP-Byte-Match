from il1 import *
b=open(S+'/crf_00cc5700.cpp').read(); init('00cc5700',b); raw(b,n=1,m=30)
J=[(b,'0')]
for n,a,c in (('a','new (nd + i) A3(od[i]);','new (&nd[i]) A3(od[i]);'),('b','new (nd + i) A3(od[i]);','{ const A3& s_ = od[i]; new (nd + i) A3(s_); }'),('c','new (nd + i) A3(od[i]);','{ void* const p_ = nd + i; new (p_) A3(od[i]); }'),('e','new (nd + i) A3(od[i]);','{ A3* const p_ = nd + i; const A3* const s_ = od + i; new (p_) A3(*s_); }'),('f','new (nd + i) A3(od[i]);','new ((char*)nd + i * 12) A3(od[i]);'),('g','for (int i = 0; i < k; i++) a[i] = s[i];','for (int i = 0; i < k; i++) { E& t = a[i]; t = s[i]; }'),('h','for (int i = 0; i < k; i++) a[i] = s[i];','for (int i = 0; i < k; i++) *(a + i) = *(s + i);'),('i','for (int i = 0; i < k; i++) a[i] = s[i];','for (int i = 0; i < k; i++) { const E& t = s[i]; a[i] = t; }'),('j','new (&d[i]) A3;','new (d + i) A3;'),('k','w + h','h + w')):
  if a in b: J.append((b.replace(a,c),n))
import itertools
ev(J,out='hp/il9'); s=open(S+'/hp/il9.cpp').read(); raw(s,n=1,m=20)
