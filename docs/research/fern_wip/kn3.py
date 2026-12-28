from hv1 import *; import itertools
s=open(S+'/hp/kn2.cpp').read(); init('00f03e80',s); J=[]
W=['hkV& w = m_48;','hkV* pw = &m_0; pw += 3; hkV& w = *pw;','hkV* pw = (hkV*)this; pw += 3; hkV& w = *pw;','Q* pq = this; hkV& w = pq->m_48;','hkV& w = *(&m_0 + 3);','hkV& w = (&m_0)[3];']
i=s.index('const V4 a = vec_ld'); e=s.index('hkV& w = m_48'); 
def splitst(t): return [x.strip()+';' for x in t.split(';') if x.strip()]
M=splitst(s[i:e]); print(len(M)); print(M)
R=[('qa.q','qb.q')]
xx=[k for k,x in enumerate(M) if 'bw, x)' in x][0]; yy=[k for k,x in enumerate(M) if 'aw, x)' in x][0]
P=['(const V4&)qa_.q','(*(const V4*)&qa)','vec_ld(0, (const float*)&qa)','vec_ld(0, &qa.q)','(*(volatile const V4*)&qa.q)','qa.q','((const UF&)qa).q','aa']
for (a,w),(b,p),(c,d),mv in itertools.product(enumerate(W),enumerate(P),enumerate(['vec_ld(0, &qa.q)','vec_ld(0, (const float*)&qa)','qa.q','((const UF&)qa).q']),range(4)):
  m=[x.replace('const V4 a = vec_ld(0, &qa.q)','const V4 a = '+d) for x in M]; m[xx]='x = vec_nmsub(%s, bw, x);'%p
  if p=='aa': m[xx]='const V4 aa = qa.q; '+m[xx].replace('vec_nmsub(aa','vec_nmsub(aa')
  t=s[:i]+' '.join(m)+' '+s[e:]
  t=t.replace('hkV& w = m_48;',w if mv<2 else ''); 
  if mv==1: t=t.replace('m_16 = qa;','(*(hkV*)&m_16).q = qa.q;')
  if mv==2: t=t.replace('hkV& v = m_32;',w+' hkV& v = m_32;')
  if mv==3: t=t.replace('m_16 = qa;',w+' m_16 = qa;')
  J.append((t,(a,b,c,mv)))
print(len(J)); ev(J,out='hp/kn3',top=6); raw(open(S+'/hp/kn3.cpp').read(),n=0,m=50)
