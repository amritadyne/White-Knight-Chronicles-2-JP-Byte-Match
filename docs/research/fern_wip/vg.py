# verify gm/*.cpp with the flags their prefix gets; args: files; moves nothing, prints failures
import os,re,sys,glob
import bat
S=os.environ['S']
for f in sys.argv[1:]:
    s=open(f).read()
    for m,a in re.findall(r'// as (\S+) (\w+)',s):
        one=re.sub(r'// as \S+ \w+\n?','',s).rstrip()+'\n// as %s %s\n'%(m,a)
        r,_=bat.score(a,[one])
        print(os.path.basename(f),a,r[0])
