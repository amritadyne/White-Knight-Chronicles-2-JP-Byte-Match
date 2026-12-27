from g9 import *
import sys
def pad(a,l,pre,N):
    O=[]
    for n in N:
        O.append(HD+''.join('extern int p%d;'%i for i in range(n))+'\n'+CI+BI+pre+l)
    V(a,O,show=300)
r=range(int(sys.argv[1]),int(sys.argv[2]))
pad('00f2cb08',F3%v3[0],'',r)
pad('00f2cb08',F3%v3[0],F1+F2,r)
pad('00f2d330',F5%v5[0],'',r)
