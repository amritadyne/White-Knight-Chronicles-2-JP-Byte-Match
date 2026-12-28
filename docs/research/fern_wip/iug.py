from iu2 import *
s=open(S+'/hp/iuf.cpp').read(); init('00e7ca30',s)
cp='static void cp(T* e, const T* s, int n) { for (; --n >= 0;) e[n] = s[n]; }'; assert cp in s
CP=['static void cp(T* e, const T* const& s, int n) { for (; --n >= 0;) e[n] = s[n]; }','static void cp(T* const& e, const T* s, int n) { for (; --n >= 0;) e[n] = s[n]; }','static void cp(T* e, const T* s, int n) { for (; --n >= 0;) { const T& v = s[n]; e[n] = v; } }','static void cp(T* e, const T* s, int n) { for (; --n >= 0;) { T v = s[n]; e[n] = v; } }','static void cp(T* e, const T* s, int n) { for (; --n >= 0;) e[n] = *(const T*)((const char*)s + n * 4); }','static void cp(void* e_, const void* s_, int n) { T* e = (T*)e_; const T* s = (const T*)s_; for (; --n >= 0;) e[n] = s[n]; }','static void cp(void* e_, const void* s_, int n) { const T* s = (const T*)s_; T* e = (T*)e_; for (; --n >= 0;) e[n] = s[n]; }']
nk=re.search(r'static inline Ck\* nk\(\) \{.*?\n',s).group(0).rstrip(); print(nk)
g=re.search(r'  void\* gt\(int r, int c\) \{.*?\n',s).group(0)
from iu4 import G,NK
nsx=re.search(r'if \(!sp\) .*?dst = sp;',s).group(0); print(nsx)
cur=dict(nk=nk)
r=cds('00e7ca30',s,[('cp',cp,CP),('nk',nk,[x for x in NK if x!=nk]),('g',g,G),('ns',nsx,['if (!sp) sp = nk(); dst = sp;','if (!sp) sp = new Ck; dst = sp;','if (sp == 0) { Ck* q = nk(); sp = q; } dst = sp;','if (!sp) { Ck* const q = nk(); dst = q; } else dst = sp;'])],secs=60,out='hp/iug'); raw(r,n=0,m=40)
