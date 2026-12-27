from alt import *
g=open(S+'/gm/u2_00abf810.cpp').read()
ic=re.search(r'static inline void ic\(.*',g); ip=re.search(r'static inline void %s\(.*'%('ip2' if 'ip2(&' in g else 'ip'),g)
s=open(S+'/keep/hj_00abf994.cpp').read()
use=re.search(r'(ip2?)\(&p->m_492\)',s)[1]; print(use, ip[0][:30])
s=s.replace('q->m_4 = 0; q->m_0 = 0;','q->m_0 = 0; q->m_4 = 0;')
nm=ip[0].split('(')[0]; 
s=re.sub(r'static inline void %s\(.*'%use,lambda m:ip[0].replace(nm,'static inline void '+use),s)
run('00abf994',[s],500)
print(re.search(r'\nvoid f\(.*',s)[0])
