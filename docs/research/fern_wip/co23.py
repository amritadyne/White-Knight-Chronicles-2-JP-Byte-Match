from co22 import *
TY={'u':'u32','i':'int','z':'__SIZE_TYPE__','n':'unsigned int'}
def m23(a,q,i,e,inn,ret,out,k='u',o='t',r='0',d=0):
  s=m20(a,q,i,e,o=o,r=r,d=d)
  s=s.replace('static inline u32 lxfrm(','static inline %s lxfrm('%TY[ret]).replace('u32 c = 0;','%s c = 0;'%TY[inn])
  j=s.index('Bs<E> fn_0104ebb4('); t=s[j:].replace('  u32 c; Bs<E> s;','  %s c; Bs<E> s;'%TY[out]).replace('u32 k = ','%s k = '%TY[k])
  return s[:j]+t
if __name__=='__main__':
  J=[(m23(a,q,i,e,inn,ret,out,k),a+q+i+str(e)+inn+ret+out+k) for a,q in ('1a','1E','2a','2b','3b','3e','5a','5E') for i in '0' for e in (0,1) for inn in 'ui' for ret in 'ui' for out in 'ui' for k in 'ui' ]
  print(len(J))
  with ThreadPoolExecutor(4) as p: R=list(p.map(lambda j:(ordr(j[0]),fe(j[0])),J))
  d=defaultdict(list)
  for r,j in zip(R,J):
    if r[1]: d[(r[1][0],r[0],r[1][3])].append(j[1])
  for k in sorted(d,key=lambda k:(-k[0],k[2]))[:30]: print(k,len(d[k]),d[k][:6])
