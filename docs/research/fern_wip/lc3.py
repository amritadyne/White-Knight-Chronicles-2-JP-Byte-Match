from hv1 import *; import itertools
s=open(S+'/hp/lc1.cpp').read(); init('00f7c428',s); J=[]
i=s.index('void f(Qs* p, int n) {'); j=s.index('// as',i); C='n4(s[0].r, s[1].r, s[2].r, s[3].r); '
C2='n4(a[0].r, a[1].r, a[2].r, a[3].r); '
ST=['s = s + 4; ','s += 4; ','s = &s[4]; ','s++; s++; s++; s++; ','s = 4 + s; ']
LP=['for (int i = m; i != 0; i--) { %s}','for (int i = 0; i != m; i++) { %s}','for (int i = 0; i < m; i++) { %s}','int i = m; while (i != 0) { %si--; }','int i = m; if (i) do { %s} while (--i != 0);']
PR=['Qs* s = p; ','Qs* const b = p; Qs* s = b; ','Qs* s = p; Qs* const b = p; ','int m4 = m * 4; Qs* s = p; ']
TL=['Qs* const t = s; for (int j = 0; j != n - m * 4; j++) t[j].r.n1();','Qs* t = s; for (int j = 0; j != n - m * 4; j++) { t[j].r.n1(); }','const int k = n - m * 4; for (int j = 0; j != k; j++) s[j].r.n1();','const int k = n - m * 4; Qs* t = s; for (int j = 0; j < k; j++) t[j].r.n1();','Qs* t = s; for (int j = n - m * 4; j != 0; j--, t++) t->r.n1();','Qs* t = p - -(m * 4); for (int j = n - m * 4; j != 0; j--, t++) t->r.n1();','Qs* t = (Qs*)((u32)p + (u32)m * 192); for (int j = n - m * 4; j != 0; j--, t++) t->r.n1();','Qs* t = (Qs*)((char*)p + m * 192); for (int j = n - m * 4; j != 0; j--, t++) t->r.n1();','Qs* t = p + m * 4; for (int j = 0; j != n - m * 4; j++) t[j].r.n1();']
SG=['int n','s32 n','const int n']
for (a,st),(b,lp),(c,pr),(d,tl) in itertools.product(enumerate(ST),enumerate(LP),enumerate(PR),enumerate(TL)):
  J.append((s[:i]+'void f(Qs* p, int n) { const int m = n / 4; '+pr+lp%(C+st)+' '+tl+' }\n'+s[j:],(a,b,c,d)))
print(len(J)); ev(J,out='hp/lc3',top=4); raw(open(S+'/hp/lc3.cpp').read(),n=0,m=60)
