from hv1 import *; import itertools
s=open(S+'/hp/kb7_2.cpp').read(); init('00fe5938',s)
A=[('j->m_16 = r1;',['j->m_16 = r1;','{ V4& q = j->m_16; q = r1; }','(&j->m_0)[1] = r1;','vec_st(r1, 16, (float*)j);','vec_st(r1, 0, &j->m_16);','*(hkV*)&j->m_16 = *(hkV*)&r1;','((hkV*)&j->m_16)->q = r1;']),
('((float*)&j->m_16)[3] = z;',['((float*)&j->m_16)[3] = z;','((float*)j)[7] = z;','((float*)&j->m_0)[7] = z;','(*(hkV*)&j->m_16).f_()[3] = z;'][:3]),
('((float*)&j->m_0)[3] = inv;',['((float*)&j->m_0)[3] = inv;','((float*)j)[3] = inv;']),
('J* j = *o;',['J* j = *o;','J*& oo = *o; J* j = oo;','J* const j = *o;','J* j = o[0]; J* j2 = j;','J& jr = **o; J* j = &jr;']),
('J* k = *o;',['J* k = *o;','J* k = j;','']),('*o = k + 1;',['*o = k + 1;','J* k = *o; *o = k + 1;','J* k = (*o)++;'])]
J=[]
for c in itertools.product(*[range(len(a)) for _,a in A]):
  if (c[4]==2)!=(c[5]>0): continue
  t=s
  for (o,a),k in zip(A,c):
    assert o in t; t=t.replace(o,a[k])
  J.append((t,c))
print(len(J)); ev(J,out='hp/kb8',top=5); raw(open(S+'/hp/kb8.cpp').read(),n=0,m=40)
