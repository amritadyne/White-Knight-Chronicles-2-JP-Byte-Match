import sys; U9=sys.argv[1:]; sys.argv=['x','1']
from fz import *
k=ast.literal_eval(open(S+'/b5_%s.txt'%U9[0]).read().split('\n')[int(U9[1])]); s=wrap(ext(fr.frq(U9[2])))(k); open(S+'/jbase.cpp','w').write(s)
i=s.index('struct cache {'); print(s[i:])
