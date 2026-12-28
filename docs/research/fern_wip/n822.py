import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n821 import *
for g in ('g0','g1'): open(S+'/w_%s.cpp'%g,'w').write(wb(OT,gl=G[g],f=V['ac']))
