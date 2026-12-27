from g12 import *
from g11 import R,z
for i in (0,4):
    run('00f2d330',lambda n:HD+R+''.join('extern int p%d;'%i for i in range(n))+'\n'+CI+BI+F5%z[i],420)
