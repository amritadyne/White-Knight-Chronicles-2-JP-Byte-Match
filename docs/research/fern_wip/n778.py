import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n776 import *
J=[(ch('a','1','0',o,n),o+'%03d'%n) for o,w in (('J',range(364,372)),('K',range(359,367)),('D',range(343,351)),('d',range(330,420,3)),('k',range(330,420,3))) for n in w]
r=run(A,SY,J,['-O2']); print(' '.join('%s:%s'%(x[1],x[0]) for x in sorted(r,key=lambda x:x[1])))
