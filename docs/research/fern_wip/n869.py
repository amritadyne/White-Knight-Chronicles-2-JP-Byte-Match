import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n863 import *
AIP=R(('struct Oi_@ { bool f;','struct Oi_@ { bool f;'))
if __name__=='__main__':
  J=[(fp(o,n,V[p]),k+p+','+str(n)) for k,o in (('J',J0),('W',J0+'#define XS_TDW 1\n'),('3',J0+'#define XS_TDW 3\n')) for p in ('psg',) for n in range(1,150,7)]
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r][:20]); print(' '.join('%s:%d'%(x[1],x[0]) for x in sorted(r,key=lambda x:(x[1].split(',')[0],int(x[1].split(',')[1])))));open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
