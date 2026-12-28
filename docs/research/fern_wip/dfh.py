import os,sys,difflib,re
from swd import *
import bat
S=os.environ['S']; a=sys.argv[1]; s=open(sys.argv[2] if len(sys.argv)>2 else S+'/h_%s.cpp'%a).read(); T=bat.target(a)
sy=sys.argv[3] if len(sys.argv)>3 else 'fn_'+a
r=compf(sy,1,s,['-O3','-fno-strict-aliasing','-fno-exceptions'])[1]
for l in list(difflib.unified_diff(T,r,lineterm='',n=1))[2:int(os.environ.get('N','90'))]: print(l)
