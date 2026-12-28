import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n776 import *
J=[(ch('a','1','0',o,n),o+'%03d'%n) for o in 'JKD' for n in range(340,480,5)]
r=run(A,SY,J,['-O2']); print(' '.join('%s:%s'%(x[1],x[0]) for x in sorted(r,key=lambda x:x[1])))
