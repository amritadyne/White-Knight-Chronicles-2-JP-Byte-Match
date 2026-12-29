# open functions with a guard byte tested and set by hand (function-local static)
import subprocess,re,sys
ls=[l.split() for l in open('build/heron/openall.txt')]
import os
todo=[a[0] for a in ls if a[0]<'00a1ff20' and not os.path.exists('build/try/ti/done/%s.cpp'%a[0])]
out=[]
for i in range(0,len(todo),40):
    t=subprocess.run(['bash','build/heron/LL.sh']+todo[i:i+40],capture_output=True,text=True).stdout
    out.append(t)
open('build/heron/LLall.txt','w').write(''.join(out))
