import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n811 import *
J=[(pw(n,1,w=w),'%d,%d'%(w,n)) for w,a,b,c in ((20,262,300,2),(60,60,260,8),(6,310,350,3)) for n in range(a,b,c)]
r=sc(J,A=AW,Y=YW); print(' '.join('%s:%d'%(x[1].split(':')[0],x[0]) for x in sorted(r,key=lambda x:(x[1].split(',')[:1],int(x[1].split(',')[1].split(':')[0])))))
