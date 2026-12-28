from co23 import *
TY['l']='unsigned long'
LPS['j']='for (c = l - f; (u32)c > 0; ) { s.resize(c); @@ }'
def m24(a,q,i,e,tys,lo='a',o='t',r='0',d=0):
  inn,ret,out,k=tys
  s=m20(a,q,i,e,o=o,r=r,d=d,lo=lo)
  s=s.replace('static inline u32 lxfrm(','static inline %s lxfrm('%TY[ret]).replace('u32 c = 0;','%s c = 0;'%TY[inn])
  j=s.index('Bs<E> fn_0104ebb4('); t=s[j:].replace('  u32 c; Bs<E> s;','  %s c; Bs<E> s;'%TY[out])
  t=t.replace('const u32& k = @','const %s& k = @'%TY[k]).replace('u32 k = ','%s k = '%TY[k]).replace('u32& k = ','%s& k = '%TY[k])
  t=re.sub(r'const u32& z_ = k','const %s& z_ = k'%TY[k],t) if k!='u' else t
  return s[:j]+t
def runj(J,top=24):
  with ThreadPoolExecutor(4) as p: R=list(p.map(lambda j:(ordr(j[0]),fe(j[0])),J))
  d=defaultdict(list)
  for r,j in zip(R,J):
    if r[1]: d[(r[1][0],r[0],r[1][3])].append(j[1])
  for k in sorted(d,key=lambda k:(k[2]))[:top]: print(k,len(d[k]),d[k][:6])
if __name__=='__main__':
  J=[(m24(a,q,i,e,t,lo),a+q+i+str(e)+''.join(t)+lo) for a,q in ('1a','1E','2b','3b','3E') for i in '0' for e in (0,1) for t in itertools.product('ui','uil','iul','ui') for lo in 'ag' ]
  J+=[(m24('3',q,'0',e,t,lo),'3'+q+'0'+str(e)+''.join(t)+lo) for q in 'be' for e in (0,1) for t in itertools.product('l','ul','ul','ul') for lo in 'ag' ]
  print(len(J)); runj(J)
