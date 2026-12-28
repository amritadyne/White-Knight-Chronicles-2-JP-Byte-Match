from hv1 import *; import itertools
s=open(S+'/hp/km1.cpp').read(); init('00cc0ca4',s); J=[]
i=s.index('int f_('); e=s.index('// as'); rt=s[s.index('return m.col(0)'):e]
DS=[('W& x = col(0); W& y = col(1); W& z = col(2); ','x','y','z'),('','a','col(1)','col(2)'),('W& y = col(1); W& z = col(2); ','a','y','z'),('W& y = b; W& z = c; ','a','y','z'),('','a','b','c'),('W& x = a; W& y = b; W& z = c; ','x','y','z'),('','col(0)','col(1)','col(2)')]
MS=[('const W& u = m.a; const W& v = m.b; const W& w = m.c; ','u','v','w'),('','m.a','m.b','m.c'),('const W& v = m.b; const W& w = m.c; ','m','v','w'),('const W& u = m.col(0); const W& v = m.col(1); const W& w = m.col(2); ','u','v','w'),('','m.col(0)','m.col(1)','m.col(2)')]
AC=[('((UF&)%s).f[%d]','((UF&)%s).i[%d]'),('%s.at(%d)','((int*)&%s)[%d]'),('(*(UF*)&%s).f[%d]','(*(UF*)&%s).i[%d]')]
ST='x0=a0;y1=b1;z2=c2;Wx;Wy;Wz;x1=b0;y0=a1;x2=c0;z0=a2;y2=c1;z1=b2'.split(';')
CALL=['M3 r; r.tr(m); ','M3 r; tr2(r, m); ','M3 r = trv(m); ','M3 r; M3* const p = &r; p->tr(m); ']
for (a,d),(b,m),(c,ac),(f,cl),o in itertools.product(enumerate(DS),enumerate(MS),enumerate(AC),enumerate(CALL),range(2)):
  if '.' in d[1] and c==1: pass
  dn=dict(zip('xyz',d[1:])); mn=dict(zip('abc',m[1:])); B=(d[0]+m[0]) if o else (m[0]+d[0])
  if m[1]=='m' and c==1: continue
  for x in ST:
    B+= (ac[1]%(dn[x[1]],3)+' = 0; ') if x[0]=='W' else '%s = %s; '%(ac[0]%(dn[x[0]],int(x[1])),ac[0].replace('UF&','const UF&').replace('UF*','const UF*')%(mn[x[3]],int(x[4])))
  t=s[:i].replace('inline W& col(int i)','inline void tr(const M3& m); inline W& col(int i)',1)+'inline void M3::tr(const M3& m) { '+B+'}\nstatic inline void tr2(M3& r, const M3& m) { r.tr(m); } static inline M3 trv(const M3& m) { M3 r; r.tr(m); return r; }\nint f_(const M3& m, float t) { '+cl+rt+s[e:]
  J.append((t,(a,b,c,f,o)))
print(len(J)); ev(J,out='hp/km3',top=6); raw(open(S+'/hp/km3.cpp').read(),n=0,m=50)
