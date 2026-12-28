import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n490; from n490 import *
JJ=list(J)
b6=open(S+'/w85.cpp').read()
def alt(n,fr,un): 
  t=b6.replace(fo,fr).replace('r[i].un(',un)
  JJ.append((t,n))
alt('p1','for (int i = 0; i < k; i++, r++) {','r->un(')
alt('p2','for (int i = 0; i < k; r++, i++) {','r->un(')
alt('p3','for (int i = k; i > 0; i--, r++) {','r->un(')
alt('p4','for (const Pr* z = r + k; r != z; r++) {','r->un(')
# un with pointer to kh
for nm,fr in (('q1','for (int i = 0; i < k; i++) {'),('q2','for (int i = 0; i < k; i++, r++) {')):
  un='uq((const u16*)&%s, '%('r[i]' if nm=='q1' else '*r')
  t=b6.replace(fo,fr).replace('r[i].un(',un)
  i=t.index('  inline void un('); j=t.index('\n',i); f=t[i:j]
  for m,(ld,ky) in {'a':('*(const VS*)(z_ - 3)','(u32)z_[0] << 16 | z_[4]'),'b':('*(const VS*)z_','(u32)z_[3] << 16 | z_[7]')}.items():
    g=f.replace('inline void un(','static inline void uq(const u16* z_, ').replace(') const {',') {'); g=re.sub(r'VS u = [^;]*;','VS u = %s;'%ld,g).replace('this->key()',ky)
    t2=t.replace(f,f+'\n'+g).replace('uq((','Pr::uq((')
    if m=='a': t2=t2.replace('(const u16*)&r[i]','&r[i].kh').replace('(const u16*)&*r','&r->kh')
    t2=t2.replace('Pr {','Pr {',1)
    # drop trailing brace of struct moved
    JJ.append((t2,nm+m))
r=run('01022dc8',SY2,JJ,HK); T={}
for z_ in r: T[JJ[z_[2]][1]]=(z_[0],z_[1][:300] if z_[0]>9000 else '')
print({k:v for k,v in T.items() if k in('p1','p2','p3','p4','q1a','q1b','q2a','q2b')}); print(sorted((v[0],k) for k,v in T.items())[:5])
import bat
for z_ in r:
  t,n=JJ[z_[2]]
  if z_[0]<9000:
    o=bat.target
from dual_c import comp
hits=[]
for t,n in JJ:
  try: B=comp(SY2,t,HK)
  except Exception as e: print(e); break
  if any(re.match(r'addi r\d+,r\d+,-6$',l) for l in B): hits.append((T[n][0],n))
print(sorted(hits)); print({k:v[0] for k,v in T.items() if k.startswith(('kp','kst'))})
