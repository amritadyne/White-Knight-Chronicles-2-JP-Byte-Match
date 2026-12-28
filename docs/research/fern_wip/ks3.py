from hv1 import *; import itertools
w=sys.argv[1]
if w=='tv':
  s=open(S+'/hp/ks2.cpp').read(); init('00d8bec8',s); J=[]
  c0=re.search(r'Tf4\(\) \{\} Tf4\(const Tf4& o\) \{.*?\}',s)[0]; l0=s[s.index('m_24->gv(i, n, v);')+18:s.index('}\n// as')]; print(l0)
  tp0=re.search(r'static inline void tp\(.*?\}\n',s)[0]
  L=['const Tf4 t = m_32; int k = n - 1; do { tp(v[k], t, v[k]); } while (--k >= 0); ','const Tf4 t = m_32; int k = n - 1; do { tp(v[k], t, v[k]); k--; } while (k >= 0); ','const Tf4 t = m_32; W* p = v + n - 1; int k = n - 1; do { tp(*p, t, *p); p--; k--; } while (k >= 0); ','const Tf4 t = m_32; W* p = v; p += n; p--; int k = n - 1; do { tp(*p, t, *p); p--; k--; } while (k >= 0); ','const Tf4 t = m_32; W* p = v + (n - 1); int k = n - 2; do { tp(*p, t, *p); p--; } while (--k >= -1); ']
  P=list(itertools.permutations(range(4)))
  RD=['o.c0.q','o.col(1).q','o.col(2).q','o.col(3).q']; R0=['o.col(%d).q'%i for i in range(4)]
  for f in range(4):
    for p in P:
      r=RD if f%2==0 else R0
      cc='Tf4() {} Tf4(const Tf4& o) { '+' '.join('const V4 a%d = %s;'%(k,r[k]) for k in p)+(' c0.q = a0; ' if f<2 else ' col(0).q = a0; ')+'col(1).q = a1; col(2).q = a2; col(3).q = a3; }'
      for i,l in enumerate(L): J.append((s.replace(c0,cc).replace(l0,' '+l),(f,p,i)))
if w=='ls':
  s=open(S+'/hp/ks_ls.cpp').read(); init('00d86e08',s); J=[]
  c0=re.search(r'static inline void cen\(.*?\} static inline void hal\(.*?\}\n',s)[0]
  T0='cen(m_64, o); hal(m_48, o); '; assert T0 in s
  Q=['m_64','m_48']; K=['vec_madd(half_(), X.q, ZERO())','vec_madd(X.q, half_(), ZERO())']
  D=['M.q = K; ','vec_st(K, 0, &M.q); ','W y; y.q = K; M = y; ','((UF&)M).q = K; ','vec_st(K, 0, (float*)&M); ','vec_st(K, N, (float*)this); ']
  SM=[('W c; c.add(o.a, o.b); ','W d; d.sub(o.b, o.a); '),('W c; c.q = vec_add(o.a.q, vec_ld(16, (const float*)&o)); ','W d; d.q = vec_sub(vec_ld(16, (const float*)&o), o.a.q); '),('W c; c.q = vec_add(o.a.q, o.b.q); ','W d; d.q = vec_sub(o.b.q, o.a.q); ')]
  U=re.findall(r'o\.a\.mi\([^;]*; o\.b\.ma\([^;]*; ',s)[0]
  for (a,k),(b,d),(c,sm) in itertools.product(enumerate(K),enumerate(D),enumerate(SM)):
    for u in range(3):
      t=sm[0]+d.replace('K',k).replace('X','c').replace('M','m_64').replace('N','64')+sm[1]+d.replace('K',k).replace('X','d').replace('M','m_48').replace('N','48')
      x=s.replace(T0,t)
      if u==1: x=x.replace(U,'W& mx = o.b; o.a.mi(o.a, a.a); mx.ma(mx, a.b); ')
      if u==2: x=x.replace(U,'o.un(o, a); ').replace('struct Aa { W a, b;','struct Aa { W a, b; inline void un(const Aa& x, const Aa& y) { a.mi(x.a, y.a); b.ma(x.b, y.b); }')
      J.append((x,(a,b,c,u)))
print(len(J)); ev(J,out='hp/ks3_'+w,top=5); raw(open(S+'/hp/ks3_%s.cpp'%w).read(),n=0,m=45)
if w=='ls':
  J2=[j for j in J if j[1][2]==0]; print('---'); ev(J2,out='hp/ks3_ls0',top=8); raw(open(S+'/hp/ks3_ls0.cpp').read(),n=0,m=45)
