# cmpn.py A B: difference with register numbers hidden
import sys,re,bat,difflib,subprocess
n=lambda I:[re.sub(r'\b([rf])\d+\b',r'\1',x) for x in I]
for p in sys.argv[1:]:
    a,b=p.split(':'); A,B=n(bat.target(a)),n(bat.target(b))
    d=[l for l in list(difflib.unified_diff(A,B,n=0,lineterm=''))[2:] if l[0] in '+-']
    f=subprocess.run("grep -lE '%s' src/game/* | head -2"%a,shell=True,capture_output=True,text=True).stdout.split()
    print('==',a,'->',b,len(A),len(B),'diff',len(d),f); print('  '+' ; '.join(d[:36]))
