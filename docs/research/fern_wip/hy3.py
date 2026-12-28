from hy1 import *
b=open(S+'/hp/v_00f6ed18.cpp').read(); O='const V4 x = o.a.q, y = o.b.q, z = o.c.q; a.q = x; b.q = y; c.q = z;'; assert O in b
al=[a+' '+c for a in perm(['const V4 x = o.a.q;','const V4 y = o.b.q;','const V4 z = o.c.q;']) for c in perm(['a.q = x;','b.q = y;','c.q = z;'])]
s=cds('00f6ed18',b,[('v',O,al)],secs=60); raw(s,n=0,m=30)
