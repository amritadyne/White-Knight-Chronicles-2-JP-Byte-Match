from hv1 import *; import itertools
s=open(S+'/hp/ke3c.cpp').read(); init('00decc38',s); k=s.index('struct Qu {'); e=s.index('// as'); J=[]
RB='{ const V4 q = q_.v.q, v = v_.q; const V4 d = dot3(q, v); const V4 w = vec_splat(q, 3); const V4 c = crs(q, v); V4 r = vec_madd(v, vec_madd(w, w, kh), ZERO()); r = vec_madd(d, q, r); r = vec_madd(w, c, r); q = r; }'
D3=re.search(r'static inline V4 dot3.*\n',s)[0]
for rv in range(4):
 for cr in range(3):
  R=['void V4_::sr(const Qu& q_, const V4_& v_) { const V4 q = q_.v.q, v = v_.q; const V4 d = dot3(q, v); const V4 w = vec_splat(q, 3); const V4 c = crs(q, v); V4 r = vec_madd(v, vec_madd(w, w, kh), ZERO()); r = vec_madd(d, q, r); r = vec_madd(w, c, r); this->q = vec_add(r, r); }',
   'void V4_::sr(const Qu& q_, const V4_& v_) { V4_ q = q_.v, v = v_; V4_ c; c.sc(q, v); const V4 d = dot3(q.q, v.q); const V4 w = vec_splat(q.q, 3); V4 r = vec_madd(v.q, vec_madd(w, w, kh), ZERO()); r = vec_madd(d, q.q, r); r = vec_madd(w, c.q, r); this->q = vec_add(r, r); }',
   'void V4_::sr(const Qu& q_, const V4_& v_) { const V4 q = q_.v.q; const V4 d = dot3(q, v_.q); const V4 w = vec_splat(q, 3); V4_ c; c.sc(q_.v, v_); V4 r = vec_madd(v_.q, vec_madd(w, w, kh), ZERO()); r = vec_madd(d, q, r); r = vec_madd(w, c.q, r); this->q = vec_add(r, r); }',
   'void V4_::sr(const Qu& q_, const V4_& v_) { const V4 v = v_.q, q = q_.v.q; const V4 d = dot3(q, v); const V4 w = vec_splat(q, 3); const V4 c = crs(q, v); V4 r = vec_madd(v, vec_madd(w, w, kh), ZERO()); r = vec_madd(d, q, r); r = vec_madd(w, c, r); this->q = vec_add(r, r); }'][rv]
  C=['void V4_::sc(const V4_& a, const V4_& b) { q = crs(a.q, b.q); }','void V4_::sc(const V4_& a_, const V4_& b_) { const V4 a = a_.q, b = b_.q; q = crs(a, b); }','void V4_::sc(const V4_& a_, const V4_& b_) { const V4 b = b_.q, a = a_.q; q = crs(a, b); }'][cr]
  P='struct Qu; struct V4_ { V4 q; inline void sr(const Qu& q, const V4_& v); inline void sc(const V4_& a, const V4_& b); }; struct Qu { V4_ v; }; extern "C" void stub_aa(Qu* q, const V4_* a, float f) asm(".fn_00C8AB84");\n'+D3+'inline '+C+'\ninline '+R+'\n'
  for mt,(st,ax,p,c) in enumerate([('V4_ m_96, m_112, m_128;','m_112','m_96','m_128'),('V4_ m_96[3];','m_96[1]','m_96[0]','m_96[2]'),('struct Mt { V4_ a, b, c; V4_& col(int i) { return (&a)[i]; } } m_96;','m_96.col(1)','m_96.col(0)','m_96.col(2)')]):
   for bd,B in enumerate(['Qu q; stub_aa(&q, &AX, -m); P.sr(q, P); C.sc(AX, P);','V4_& ax = AX; Qu q; stub_aa(&q, &ax, -m); V4_& p = P; p.sr(q, p); C.sc(ax, p);','V4_& p = P; V4_& ax = AX; Qu q; stub_aa(&q, &ax, -m); p.sr(q, p); C.sc(ax, p);','V4_& ax = AX; V4_& p = P; Qu q; stub_aa(&q, &ax, -m); p.sr(q, p); (&p)[2].sc(ax, p);']):
    B=B.replace('AX',ax).replace('P.',p+'.').replace(', P)',', %s)'%p).replace('= P;','= %s;'%p).replace('C.sc',c+'.sc')
    J.append((s[:k]+P+'struct Lm { char p[96]; %s char q[140]; float m_284; void f(float a, float b); };\nvoid Lm::f(float a, float b) { const float m = (b + a) * 0.5f, e = (b - a) * 0.5f; %s m_284 = e; }\n'%(st,B)+s[e:],(rv,cr,mt,bd)))
ev(J,out='hp/ke4',top=8); raw(open(S+'/hp/ke4.cpp').read(),n=0,m=60)
