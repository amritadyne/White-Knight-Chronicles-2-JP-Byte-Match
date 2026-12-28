import sys,os,re
S=os.environ['S'];s=open(sys.argv[1]).read()
for x in os.listdir(S+'/inc'): s=s.replace('#include "%s"'%x,open(S+'/inc/'+x).read())
open(sys.argv[2],'w').write(s)
