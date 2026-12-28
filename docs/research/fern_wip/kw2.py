from hv1 import *; from pm import PM2 as A; import itertools
A=A.replace('struct M3 { W a','static inline V4 hsum4(V4 d) { const V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(e, e, 4)); }\nstruct M3 { W a',1)
w=sys.argv[1]; J=[]
if w=='b':
  s=A+'''struct QB { u8 y : 4, x : 4, w : 4, z : 4; }; struct QU { u8 a, b; };
void f_(PRM) { BODY }
// as .SYM 00f9b6e4
'''
  init('00f9b6e4',s.replace('BODY','').replace('SYM','_Z2f_PKhR1W').replace('PRM','const u8* p, W& o'))
  Fi=[['((A & 15) - 7) * K','(((A >> 4) & 15) - 7) * K','((B & 15) - 7) * K','(((B >> 4) & 15) - 7) * K'],['(((A >> 0) & 15) - 7) * K','(((A >> 4) & 15) - 7) * K','(((B >> 0) & 15) - 7) * K','(((B >> 4) & 15) - 7) * K']]
  N=['muls(o, o, vec_splat(isq(hsum4(vec_madd(o.q, o.q, ZERO()))), 0)); ']
  Dc=['','const u8 a = p[0]; const u8 b = p[1]; ','const u32 a = p[0], b = p[1]; ','const int a = p[0]; const int b = p[1]; ','u8 a = p[0], b = p[1]; ']
  St=['o.at(0) = F0; o.at(1) = F1; o.at(2) = F2; o.at(3) = F3; ','o.at(1) = F1; o.at(0) = F0; o.at(3) = F3; o.at(2) = F2; ','((UF&)o).f[0] = F0; ((UF&)o).f[1] = F1; ((UF&)o).f[2] = F2; ((UF&)o).f[3] = F3; ','((UF&)o).f[1] = F1; ((UF&)o).f[0] = F0; ((UF&)o).f[3] = F3; ((UF&)o).f[2] = F2; ','s4(o, F0, F1, F2, F3); ','const float x = F0, y = F1, z = F2, w = F3; o.at(0) = x; o.at(1) = y; o.at(2) = z; o.at(3) = w; ']
  for o in ((0,1,2,3),(1,0,3,2)):
   for g,fi in enumerate(Fi):
    for (c,d),(e,t),z in itertools.product(enumerate(Dc),enumerate(St),range(2)):
      f=[fi[k].replace('A','a' if d else 'p[0]').replace('B','b' if d else 'p[1]').replace('K','(1.0f / 7.0f)') for k in o]
      for sy,pr,pre in (('_Z2f_PKhR1W','const u8* p, W& o',''),('_Z2f_PKhj','const u8* p, u32 o_','W& o = *(W*)o_; ')):
        J.append((s.replace('SYM',sy).replace('PRM',pr).replace('struct QB','static inline void s4(W& o, float x, float y, float z, float w) { o.at(0) = x; o.at(1) = y; o.at(2) = z; o.at(3) = w; }\nstruct QB').replace('BODY',pre+(d+'o.zero(); ' if z else 'o.zero(); '+d)+re.sub(r'F(\d)',lambda m:f[int(m[1])],t)+N[0]),(o[0],g,c,e,z,sy[-2:])))
if w=='c':
  s=A+'''struct SP { u32 z[8]; float m_32; void f(void*, void*, void*, W* a, void*, W* b) const; }; extern const V4 id_[4] __asm__("lbl_0157d290"); extern const W idw[4] __asm__("lbl_0157d290");
LP
void SP::f(void*, void*, void*, W* a, void*, W* b) const { BODY }
// as ._ZNK2SP1fEPvS0_S0_P1WS0_S2_ 00e5533c
'''
  init('00e5533c',s.replace('BODY','').replace('LP',''))
  X=['const V4 s = sp(t); o.q = vec_madd(s, b.q, vec_madd(vec_sub(ONE, s), a.q, ZERO()));','const V4 s = sp(t); const V4 m = vec_sub(ONE, s); const V4 x = vec_madd(m, a.q, ZERO()); o.q = vec_madd(s, b.q, x);','const V4 s = sp(t); o.q = vec_madd(vec_sub(ONE, s), a.q, ZERO()); o.q = vec_madd(s, b.q, o.q);','const V4 s = sp(t), m = vec_sub(ONE, s); const V4 A_ = a.q, B_ = b.q; o.q = vec_madd(s, B_, vec_madd(m, A_, ZERO()));']
  O=['one_()','oo_']
  I=['idw[%d]','id0[%d]']
  T=['m_32','t']
  for (a,x),(b,o),(c,i),(d,t) in itertools.product(enumerate(X),enumerate(O),enumerate(I),enumerate(T)):
    for z in range(3):
      bd=('const float t = m_32; ' if d else '')+('const W* id0 = idw; ' if c else '')
      l=[('a[0]',0),('a[1]',1),('b[0]',2),('b[1]',3)]
      if z==1: bd+='W& a1 = a[1]; W& b1 = b[1]; '; l=[('a[0]',0),('a1',1),('b[0]',2),('b1',3)]
      if z==2: bd+=''; l=[('(*a)',0),('(*(a + 1))',1),('(*b)',2),('(*(b + 1))',3)]
      bd+=''.join('lp(%s, %s, %s, %s); '%(q,i%k,q,t) for q,k in l)
      J.append((s.replace('LP','extern V4 oo_; static inline void lp(W& o, const W& a, const W& b, float t) { '+x.replace('ONE',o)+' }').replace('BODY',bd),(a,b,c,d,z)))
ys=sorted(set(re.findall(r'// as \.(\S+)',j[0])[-1] for j in J))
for n,y in enumerate(ys):
  gmk.Y=y; JJ=[j for j in J if re.findall(r'// as \.(\S+)',j[0])[-1]==y]; print(y,len(JJ)); ev(JJ,out='hp/kw2%s%d'%(w,n),top=4); raw(open(S+'/hp/kw2%s%d.cpp'%(w,n)).read(),n=0,m=30)
