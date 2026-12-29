import sys,re; sys.path.insert(0,'/tmp/claude-0'); from mx import *
a,fl=sys.argv[1],sys.argv[2]; s=load(a); s=re.sub(r'(?m)^(// flags: .*)$',lambda m:m[1]+' '+fl,s,count=1); mx(a,s,[],show=1)
