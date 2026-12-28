from hv1 import *; from pm import PM2 as A; import itertools
A=A.replace('struct M3 { W a','static inline V4 hsum4(V4 d) { const V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(e, e, 4)); }\nstruct M3 { W a',1)
w=sys.argv[1]; J=[]
if w=='a':
  ob=open(S+'/hp/ks_box.cpp').read(); m=re.search(r'static inline void ob\(.*?\}\n',ob)[0]
  s=A+m+'''struct Sh { virtual ~Sh(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void ga(const Tf4& t, float f, Aa& o) const; };
struct CL { u32 z[4]; float m_16; W m_32, m_48; bool m_64; Ar<const Sh*> m_68; void g(const Tf4& t, float r, Aa& o) const; };
static inline void box(const Tf4& t, const W& h, const W& c, float r, Aa& o) { ob(o, t, h, c, r); }
void CL::g(const Tf4& t, float r, Aa& o) const { BODY }
// as ._ZNK2CL1gERK3Tf4fR2Aa 00de5b18
'''
  init('00de5b18',s.replace('BODY',''))
  s=s.replace('inline void zero()','inline void mi(const W& a, const W& b) { q = vec_min(a.q, b.q); } inline void ma(const W& a, const W& b) { q = vec_max(a.q, b.q); } inline void zero()')
  U=['o.a.mi(o.a, a.a); o.b.ma(o.b, a.b); ','o.a.mi(o.a, a.a); o.b.ma(a.b, o.b); ','o.a.mi(a.a, o.a); o.b.ma(a.b, o.b); ','o.a.mi(a.a, o.a); o.b.ma(o.b, a.b); ']
  bx=['ob(o, t, m_32, m_48, r + m_16); ','ob(o, t, m_32, m_48, m_16 + r); ']
  for (a,u),(b,x) in itertools.product(enumerate(U),enumerate(bx)):
    lp='m_68[0]->ga(t, r, o); for (int i = 1; i < m_68.size(); i++) { Aa a; m_68[i]->ga(t, r, a); '+u+'} '
    for c,z in enumerate(['if (m_64) { X} else { L}','if (m_64) { X return; } L','if (!m_64) { L} else { X}']): J.append((s.replace('BODY',z.replace('X',x).replace('L',lp)),(a,b,c)))
if w=='b':
  s=A+'''UU
void f_(const u8* p, W& o) { BODY }
// as ._Z2f_PKhR1W 00f9b6e4
'''
  s=s.replace('1W 00f9','1W 00f9')
  init('00f9b6e4',s.replace('BODY','').replace('UU',''))
  Fi=['((p[0] & 15) - 7) * K','((p[0] >> 4) - 7) * K','((p[1] & 15) - 7) * K','((p[1] >> 4) - 7) * K']
  ords=[(1,0,3,2),(0,1,2,3)]
  N=['muls(o, o, vec_splat(isq(hsum4(vec_madd(o.q, o.q, ZERO()))), 0)); ','o.q = vec_madd(o.q, vec_splat(isq(hsum4(vec_madd(o.q, o.q, ZERO()))), 0), ZERO()); ','{ const V4 v = o.q; o.q = vec_madd(v, vec_splat(isq(hsum4(vec_madd(v, v, ZERO()))), 0), ZERO()); } ']
  Dc=['','const u8 a = p[0], b = p[1]; ','const u32 a = p[0], b = p[1]; ','const int a = p[0], b = p[1]; ','const u8 a = p[0]; const u8 b = p[1]; const int x_ = (a & 15) - 7, y_ = (a >> 4) - 7, z_ = (b & 15) - 7, w_ = (b >> 4) - 7; ']
  St=['o.at(0) = F0; o.at(1) = F1; o.at(2) = F2; o.at(3) = F3; ','const float x = F0, y = F1, z = F2, w = F3; o.at(0) = x; o.at(1) = y; o.at(2) = z; o.at(3) = w; ','((UF&)o).f[0] = F0; ((UF&)o).f[1] = F1; ((UF&)o).f[2] = F2; ((UF&)o).f[3] = F3; ','s4(o, F0, F1, F2, F3); ']
  for (a,o),(b,n),(c,d),(e,t) in itertools.product(enumerate(ords),enumerate(N),enumerate(Dc),enumerate(St)):
    for z in range(2):
      f=[Fi[k] for k in o]
      if d and c<4: f=[x.replace('p[0]','a').replace('p[1]','b') for x in f]
      if c==4: f=['%s * K'%'xyzw'[k]+'' for k in o]; f=[x.replace(' *','_ *') for x in f]
      f=[x.replace('K','(1.0f / 7.0f)') for x in f]
      J.append((s.replace('UU','static inline void s4(W& o, float x, float y, float z, float w) { o.at(0) = x; o.at(1) = y; o.at(2) = z; o.at(3) = w; }').replace('BODY',('o.zero(); ' if z else '')+d+re.sub(r'F(\d)',lambda m:f[int(m[1])],t)+n),(a,b,c,e,z)))
print(len(J)); ev(J,out='hp/kw1'+w,top=5); raw(open(S+'/hp/kw1%s.cpp'%w).read(),n=0,m=45)
