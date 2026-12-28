import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n671 import *
def tab(a,mkf,vs,kss,lo,hi,st):
  J=[]
  for dv in vs:
   for ks in kss:
    t,sy=mkf(ai(DV[dv],ks))
    for n in range(lo,hi,st): J.append((pad(t,n),dv+ks+'_%d'%n))
  r=shape(a,sy,J,['-O2']); d={J[i][1]:x for x,nn,i in r}
  for v in vs:
   for ks in kss: print(v+ks,[(n,d[v+ks+'_%d'%n]) for n in range(lo,hi,st) if n==lo or d[v+ks+'_%d'%n]!=d[v+ks+'_%d'%(n-st)]])
  open(S+'/mg_%s.cpp'%a,'w').write(J[r[0][2]][0]); open(S+'/mg_%s.sy'%a,'w').write(sy)
if __name__=='__main__':
  tab('01037248',lambda h:mk('01037248','u16','01034b60','Bs<E>&',BB['0'],h=h),'jxkD',['za'],740,830,1)
  from n672 import body,C,L,E_,X,RS
  R=lambda h:h.replace('  Bs& operator=(const Bs& s)',RS+'  Bs& operator=(const Bs& s)').replace('  '+AI+'Bs& operator=(const Bs& s)',RS+'  '+AI+'Bs& operator=(const Bs& s)')
  tab('01054074',lambda h:mk('01054074','char','01051358','double&',body(C['0'],L['0'],E_['1']),h=R(h),X=X),'jxkD',['','p'],400,760,8)
