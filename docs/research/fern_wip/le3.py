from hv1 import *; import itertools
s=open(S+'/hp/le1.cpp').read(); init('00fd0bd4',s); J=[]
i=s.index('void f_('); j=s.index('// as',i)
st=re.search(r'struct St \{.*?\};\n',s)[0]
CP=['m->t.c0 = t.c0; m->t.c1 = t.col(1); m->t.c2 = t.col(2); m->t.c3 = t.c3; ','m->t.c0 = t.c0; m->t.col(1) = t.col(1); m->t.col(2) = t.col(2); m->t.c3 = t.c3; ','{ Tf4& o = m->t; o.c0 = t.c0; ((M3&)o).b = t.col(1); ((M3&)o).c = t.col(2); o.c3 = t.c3; } ','{ const M3& r = (const M3&)t; m->t.c0 = r.a; m->t.c1 = r.col(1); m->t.c2 = r.col(2); m->t.c3 = t.c3; } ']
QS=['s.q0 = q; s.q1 = q; ']
TT=['const float w = s.a.at(3); W c; RV; c.add(t.c3, c); s.a = c; s.b = c; s.a.at(3) = w; ((int&)s.b.at(3)) = 0; ',
'const float w = s.a.at(3); RV; c.add(t.c3, c); s.a = c; b_ = c; s.a.at(3) = w; ((int&)b_.at(3)) = 0; ',
'float& w_ = s.a.at(3); const float w = w_; W c; RV; c.add(t.c3, c); s.a = c; b_ = c; w_ = w; ((int&)b_.at(3)) = 0; ',
'W c; RV; c.add(t.c3, c); W& a_ = s.a; const float w = a_.at(3); a_ = c; b_ = c; a_.at(3) = w; ((int&)b_.at(3)) = 0; ',
'const float w = s.a.at(3); RVS; s.a.add(t.c3, s.a); b_ = s.a; s.a.at(3) = w; ((int&)b_.at(3)) = 0; ']
RVV=['{ const M3& r = (const M3&)t; const V4 v = s.e.q; V4 x = vec_madd(vec_splat(v, 0), r.a.q, ZERO()); x = vec_madd(vec_splat(v, 1), r.col(1).q, x); O = vec_madd(vec_splat(v, 2), r.col(2).q, x); }','rv(OO, (const M3&)t, s.e)','{ const W& v = s.e; const V4 v0 = vec_splat(v.q, 0), v1 = vec_splat(v.q, 1), v2 = vec_splat(v.q, 2); V4 x = vec_madd(v0, t.c0.q, ZERO()); x = vec_madd(v1, t.col(1).q, x); O = vec_madd(v2, t.col(2).q, x); }']
GL=[('',''),('static inline void ms(St& s, const Tf4& t) { ','ms(s, t); ')]
HD=['m->m_144.zero(); W q; qfr(&q, t); ']
AL=['St& s = m->s; ','St& s = *(St*)(&m->t + 1); ','St& s = m->s; ']
for (a,c),(b,tt),(d,rv),e,g in itertools.product(enumerate(CP),enumerate(TT),enumerate(RVV),range(3),range(3)):
  body=tt.replace('RVS',rv.replace('OO','s.a').replace('O ','s.a.q ')).replace('RV',rv.replace('OO','c').replace('O ','c.q '))
  if 'W c;' not in body and 'c.add' in body: body='W c; '+body
  if 'b_' in body: body='W& b_ = (&s.a)[1]; '+body if g else body.replace('b_','s.b')
  elif g: continue
  if g==2: body=body.replace('W& b_ = (&s.a)[1]; ','').replace('b_ = ','W& b_ = (&s.a)[1]; b_ = ',1)
  o=[HD[0]+c+AL[0]+QS[0]+body, HD[0]+c+'St& s = m->s; '+'{ W* p = &s.a; p[2] = q; p[3] = q; } '+body, HD[0]+c+'St& s = m->s; s.sq(q); '+body][e]
  J.append((s[:i].replace(st,st.replace('W a, b, q0, q1, e;','W a, b, q0, q1, e; inline void sq(const W& q) { M3& x = *(M3*)&a; x.c = q; (&x.a)[3] = q; }'))+'void f_(const Tf4& t, Ms* m) { '+o+'}\n'+s[j:],(a,b,d,e,g)))
print(len(J)); ev(J,out='hp/le3',top=5); raw(open(S+'/hp/le3.cpp').read(),n=0,m=70)
