from hv1 import *; import itertools
s=open(S+'/hp/lf1.cpp').read(); init('00e89540',s); i=s.index('m_144 = c; ')+11; j=s.index('}\n',i); print(s[i:j]); J=[]
R={'plain':'W i; i.setf(1.0f / d.at(0), 1.0f / d.at(1), 1.0f / d.at(2)); ',
'two':'W i; i.setf(1.0f / d.at(0), 1.0f / d.at(1), 1.0f / d.at(2)); W i2; i2.setf(1.0f / d.at(0), 1.0f / d.at(1), 1.0f / d.at(2)); ',
'sel':'W i; i.setf(d.at(0) != 0.0f ? 1.0f / d.at(0) : 0.0f, d.at(1) != 0.0f ? 1.0f / d.at(1) : 0.0f, d.at(2) != 0.0f ? 1.0f / d.at(2) : 0.0f); ',
'byc':'W i; { const W e = d; i.setf(1.0f / e.at(0), 1.0f / e.at(1), 1.0f / e.at(2)); } ',
'byr':'W i; { const W& e = d; i.setf(1.0f / e.at(0), 1.0f / e.at(1), 1.0f / e.at(2)); } ',
'vol':'W i; float* p = &d.at(0); float* p1 = p + 1; float* p2 = p + 2; i.setf(1.0f / *p, 1.0f / *p1, 1.0f / *p2); ',
'mul':'W i; i.setf(1.0f / d.at(0) * 1.0f, 1.0f / d.at(1) * 1.0f, 1.0f / d.at(2) * 1.0f); ',
'pre':'W i; const float a0 = d.at(0), a1 = d.at(1), a2 = d.at(2); const float b0 = d.at(0), b1 = d.at(1), b2 = d.at(2); i.setf(1.0f / a0, 1.0f / b1, 1.0f / b2); ',
'inp':'W i; d.at(0) = 1.0f / d.at(0); d.at(1) = 1.0f / d.at(1); d.at(2) = 1.0f / d.at(2); i.setf(d.at(0), d.at(1), d.at(2)); ',
'inp2':'W i; i.setf(d.at(0) = 1.0f / d.at(0), d.at(1) = 1.0f / d.at(1), d.at(2) = 1.0f / d.at(2)); ',
'asm':'W i; const float *q0 = &d.at(0), *q1 = &d.at(1), *q2 = &d.at(2); i.setf(1.0f / *q0, 1.0f / *q1, 1.0f / *q2); (void)*q1; (void)*q2; ',
'e2':'W e; e.sub(m_48, m_32); W i; i.setf(1.0f / e.at(0), 1.0f / e.at(1), 1.0f / e.at(2)); ',
'e3':'W e; e = d; W i; i.setf(1.0f / e.at(0), 1.0f / e.at(1), 1.0f / e.at(2)); ',
'fn':'W i; iv(i, d); ','fn2':'W i; iv(i, d); W k; iv(k, d); ','fv':'W i = ivv(d); ','fv2':'W i; i = ivv(d); '}
FN='static inline void iv(W& o, const W& d) { o.setf(1.0f / d.at(0), 1.0f / d.at(1), 1.0f / d.at(2)); }\nstatic inline W ivv(const W& d) { W o; o.setf(1.0f / d.at(0), 1.0f / d.at(1), 1.0f / d.at(2)); return o; }\nvoid Q::f('
pl=R['plain']; assert pl in s
AMs=['am(m_80, m_64, d, 0.0625f); ','{ W t; t.mul(d, 0.0625f); m_80.add(m_64, t); } ','{ W t = d; t.mul(t, 0.0625f); m_80.add(m_64, t); } ','{ W t = m_64; W e = d; e.mul(e, 0.0625f); t.add(t, e); m_80 = t; } ']
SC=['m_96.mul(i, 16.0f); ','i.mul(i, 16.0f); m_96 = i; ','m_96 = i; m_96.mul(m_96, 16.0f); ','m_96.mul4(i, W16()); ']
am=re.search(r'am\(m_80[^;]*; ',s)[0] if 'am(m_80' in s else re.search(r'am\(y[^;]*; ',s)[0]
sc=[x for x in SC if x in s]; print(am,sc)
for (k,r),(b,a),(c,m) in itertools.product(R.items(),enumerate(AMs),enumerate(SC[:3])):
  t=s.replace(pl,r).replace(am,a).replace('void Q::f(',FN,1)
  t=t.replace(sc[0],m) if sc else t
  J.append((t,(k,b,c)))
ev(J,out='hp/lf3',top=8); raw(open(S+'/hp/lf3.cpp').read(),n=0,m=40)
