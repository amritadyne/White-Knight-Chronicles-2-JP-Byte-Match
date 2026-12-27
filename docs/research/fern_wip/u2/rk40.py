T1=open(__import__('os').environ['S']+'/u2/rk39.py').read(); exec(T1[:T1.index("r=tryd")])
r=tryd.score('00b2f3c0',V,['-O3']); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],r[i][1]); 
open(S+'/u2/f3c0_a.cpp','w').write(V[i])
s=s.replace('void rel()','int d2() const { fn_0105b108(&rw_); int n = --((Sb*)this)->m_16; fn_0105b068(&rw_); return n; } int d3() volatile { fn_0105b108(&rw_); int n = --m_16; fn_0105b068(&rw_); return n; } void rel()').replace('int m_16;','mutable int m_16;')
V=[];N=[]
B=['fn_0105b108(&rw_); int n = --s->m_16; fn_0105b068(&rw_); if (n == 0) DD','if (s->dc() == 0) DD','if (s->d2() == 0) DD','if (s->d3() == 0) DD','if (((const Sb*)s)->d2() == 0) DD','int n = s->dc(); if (n) return; DD','if (((volatile Sb*)s)->d3() == 0) DD']
DD=['((const Sb*)s)->ds2();','{ const Sb* p = s; p->ds2(); }','{ void* v = s; ((Sb*)v)->dst(); }','s->dst();','s->ds2();','{ u32 v = (u32)s; ((Sb*)v)->dst(); }','{ g_m.lk(); s->ck(); fn_00b3227c(s); g_m.ul(); }']
for t,q in (('Sb* s','P2Sb'),('const Sb* t','PK2Sb'),('void* t','Pv')):
 for b in B:
  for d in DD:
   V.append(s+'void f(%s) { %s%s }\n// as ._Z1f%s 00b2f4a0\n'%(t,'' if t=='Sb* s' else 'Sb* s = (Sb*)t; ',b.replace('DD',d),q)); N.append((t,b,d))
r=tryd.score('00b2f4a0',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1000]); open(S+'/keep/qz_00b2f4a0.cpp','w').write(V[i])
