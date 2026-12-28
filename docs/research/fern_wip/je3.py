from hv1 import *; import gmk,itertools
s=open(S+'/hp/je2-O3.cpp').read(); init('00e61cb4',s)
B='b = 16; d = 0; a = 0; c = 0;'; assert B in s
J=[(s.replace(B,' '.join('%s = %s;'%(x,'16' if x=='b' else '0') for x in p)),p) for p in itertools.permutations('abcd')]
ev(J,out='hp/je3',top=4); raw(open(S+'/hp/je3.cpp').read(),n=0,m=50)
