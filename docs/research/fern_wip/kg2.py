from hv1 import *; from cds import cds; import itertools
w=sys.argv[1]
src=open(S+'/kg1.py').read()
if w=='b':
  s=lambda a:open(S+'/hp/v_%s.cpp'%a).read()
  x=src[src.index("  t=s('00f7f010')"):src.index("if w=='c'")].replace("('n','if (n == 4) {',['if (n != 4) return; {'])","('n','if (n == 4)',['if (n != 4) return;'])").replace('kg1b','kg2b')
  exec('\n'.join(l[2:] for l in x.split('\n')[:1])+'\n'+'\n'.join(l[2:] if l.startswith('  ') else l for l in x.split('\n')[1:]))
if w=='a':
  t=open(S+'/hp/kg1a.cpp').read(); init('00d8e31c',t); i=t.index('m_32.q = '); e=t.index('}',i); J=[]
  P='static inline void st(hkV& o, const hkV& a, const hkV& b) { o.q = vec_sub(a.q, b.q); } static inline void ad(hkV& o, const hkV& a, const hkV& b) { o.q = vec_add(a.q, b.q); } static inline void ml(hkV& o, float f) { o.q = vec_madd(o.q, sp(f), ZERO()); } static inline void ml2(hkV& o, float f) { union { float f[4]; V4 q; } m; m.f[0] = f; const V4 s = vec_splat(m.q, 0); o.q = vec_madd(o.q, s, ZERO()); }\nstatic inline hkV sb(const hkV& a, const hkV& b) { hkV r; r.q = vec_sub(a.q, b.q); return r; } static inline hkV sm(const hkV& a, const hkV& b) { hkV r; r.q = vec_add(a.q, b.q); return r; }\n'
  A=['st(m_32, a.mx, a.mn);','{ hkV t; st(t, a.mx, a.mn); m_32 = t; }','m_32 = sb(a.mx, a.mn);','const hkV& mx = a.mx; const hkV& mn = a.mn; st(m_32, mx, mn);']
  M=['ml(m_32, 0.5f);','ml2(m_32, 0.5f);','{ hkV& h = m_32; ml2(h, 0.5f); }','{ hkV h = m_32; ml2(h, 0.5f); m_32 = h; }']
  k=t.index('R3::R3(')
  for (a,x),(b,y),z in itertools.product(enumerate(A),enumerate(M),range(3)):
    x2=x.replace('st(','ad(').replace('sb(','sm(').replace('m_32','m_48'); x2=re.sub(r'const hkV& mx.*?mn; ','',x2)
    if z==1: x2=x2.replace('a.mx, a.mn','a.mn, a.mx').replace('mx, mn','mn, mx')
    b_=x+' '+y+' '+x2+' '+y.replace('m_32','m_48')
    if z==2: b_=x+' '+x2+' '+y+' '+y.replace('m_32','m_48')
    J.append((t[:k]+P+t[k:i]+b_+t[e:],(a,b,z)))
  ev(J,out='hp/kg2a',top=8); r=open(S+'/hp/kg2a.cpp').read()
if w=='c':
  s=open(S+'/hp/kg1c.cpp').read(); init('00df2d68',s); J=[]
  g='struct Gd { char p[36]; u32 a : 20, fl : 2, b : 10; };'; assert g in s; i=s.index('const int m = d.m_9'); i=min(i,s.index('const Dw& e =')) ; e=s.index('}\n// as')
  Gs=[g,'struct Gd { char p[36]; u16 q; u8 a : 2, fl : 2, b : 2, c : 2; };','struct Gd { char p[36]; u16 q; u8 a : 2; u8 fl : 2; u8 b : 4; };','typedef enum { X0, X1, X2 } XE; struct Gd { char p[36]; u32 a : 18; XE fl : 2; u32 b : 12; };','struct Gd { char p[36]; u32 a : 18, fl : 2, b : 12; };','struct Gd { char p[36]; u64 a : 18, fl : 2, b : 12; };','struct Gd { char p[36]; u32 v; int g_() const { return (v >> 12) & 3; } };']
  Bs=['const int w = m_8->m_807, m = d.m_9; int a = e.m_0, b = e.m_1; if ((w & 3) < (m & 3)) a = ~a; if (w < m) b = ~b; ',
  'const int w = m_8->m_807, m = d.m_9; int a = e.m_0 << 14, b = e.m_1 << 14; if ((w & 3) < (m & 3)) a = ~e.m_0 << 14; if (w < m) b = ~e.m_1 << 14; ',
  'const int w = m_8->m_807, m = d.m_9; int a = ~e.m_0, b = ~e.m_1; if ((w & 3) >= (m & 3)) a = e.m_0; if (w >= m) b = e.m_1; ',
  'const int w = m_8->m_807, m = d.m_9; int a, b; if ((m & 3) > (w & 3)) a = ~e.m_0; else a = e.m_0; if (m > w) b = ~e.m_1; else b = e.m_1; ',
  'const int w = m_8->m_807, m = d.m_9; const int x = e.m_0, y = e.m_1; const int a = (m & 3) > (w & 3) ? ~x : x; const int b = m > w ? ~y : y; ',
  'const int w = m_8->m_807, m = d.m_9; const int x = e.m_0, y = e.m_1; const int a = (m & 3) <= (w & 3) ? x : ~x; const int b = m <= w ? y : ~y; ']
  Ss=['d.m_10 = (d.m_10 & 0x3fff) | (a << 14); d.m_12 = (d.m_12 & 0x3fff) | (b << 14); ','int a1 = a << 14, b1 = b << 14; int h0 = d.m_10 & 0x3fff, h1 = d.m_12 & 0x3fff; h0 |= a1; h1 |= b1; d.m_10 = h0; d.m_12 = h1; ','d.m_10 = (d.m_10 & 0x3fff) + (a << 14); d.m_12 = (d.m_12 & 0x3fff) + (b << 14); ']
  dec=re.search(r'const Dw& e = [^;]*; ',s)[0]
  for (a,G),(b,B),(c,X) in itertools.product(enumerate(Gs),enumerate(Bs),enumerate(Ss)):
   for u in range(2):
    B2=B.replace('(w & 3)','unsigned(w & 3)').replace('(m & 3)','unsigned(m & 3)') if u else B
    if b==1: X=X.replace('a << 14','a').replace('b << 14','b')
    t=s[:i].replace(g,G)+dec+B2+X+s[e:]
    if a==6: t=t.replace('g->fl','g->g_()')
    J.append((t,(a,b,c,u)))
  ev(J,out='hp/kg2c',top=8); r=open(S+'/hp/kg2c.cpp').read()
raw(r,n=0,m=60)
