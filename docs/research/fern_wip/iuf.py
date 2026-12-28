from iu2 import *
s=open(S+'/hp/iue.cpp').read(); init('00e7ca30',s)
raw(s,n=0,m=90)
m0=re.search(r'void ia\(int i, int c\) \{.*?\n',s).group(0); print(m0)
h='const int m = n, k = m + c; rv(k);'
CP=['static void cp(T* e, const T* s, int n) { for (int j = n - 1; j >= 0; j--) e[j] = s[j]; }','static void cp(T* e, const T* s, int n) { for (; --n >= 0;) e[n] = s[n]; }','static void cp(T* e, T* s, int n) { for (int j = n - 1; j >= 0; j--) { e[j] = s[j]; } }','static void cp(T* e, const T* s, int n) { int j = n; while (--j >= 0) e[j] = s[j]; }','static void cp(T* e, const T* s, int n) { const T* a = s + n; T* b = e + n; for (int j = n; j > 0; j--) *--b = *--a; }','static void cp(T* e, const T* s, int n) { e += n; s += n; for (int j = n - 1; j >= 0; j--) *--e = *--s; }','static void cp(T* e, const T* s, int n) { for (int j = n - 1; j >= 0; j--) { const T* p = s + j; T* q = e + j; *q = *p; } }']
BD=['cp(d + i + c, d + i, m - i); n = k;','cp(d + (i + c), d + i, m - i); n = k;','{ T* const p = d + i; cp(p + c, p, m - i); } n = k;','{ T* const p = d; cp(p + i + c, p + i, m - i); } n = k;','{ T* const q = d + i + c; T* const p = d + i; cp(q, p, m - i); } n = k;','{ const int w = m - i; T* const p = d + i; T* const q = d + i + c; cp(q, p, w); } n = k;','{ const int w = m - i; cp(&d[i + c], &d[i], w); } n = k;','{ cp(&d[i + c], &d[i], m - i); } n += c;','cp(d + c + i, d + i, m - i); n = k;']
J=[]
for a,c in enumerate(CP):
  for b,bd in enumerate(BD):
    for hh in (h,'const int m = n; rv(m + c);','const int k = n + c; rv(k); const int m = k - c;'):
      B=bd if 'k =' in hh else bd.replace('n = k','n = m + c')
      J.append((s.replace(m0,'void ia(int i, int c) { %s %s } %s\n'%(hh,B,c)),(a,b,hh[:16])))
ev(J,out='hp/iuf',top=6); raw(open(S+'/hp/iuf.cpp').read(),n=0,m=40)
