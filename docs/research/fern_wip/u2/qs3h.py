import sys; YR9=sys.argv[1:]; sys.argv=['x','1']
from qw3 import *
a=YR9[0]; k=eval(open(S+'/q2_%s.txt'%a).readline()); s=src2(*k[1:]); open(S+'/qq.cpp','w').write(s); r=comp(9997,s); T=bat.target(a); print(k[0],len(T),len(r[1])); 
O=r[1]
if len(YR9)>1: print(' ; '.join(O[:int(YR9[1])]))
else: bat.show(a,O,6000)
