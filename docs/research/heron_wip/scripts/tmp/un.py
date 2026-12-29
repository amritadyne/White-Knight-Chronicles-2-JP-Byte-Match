import re,sys,os
mt=set(open('/tmp/claude-0/s/mt').read().split()); skip=set(open('build/heron/skip.txt').read().split())
D={};c=None
for l in open('build/heron/LLall.txt'):
    if l.startswith('== '): c=l.split()[1]; D[c]=[]
    else: D[c].append(re.sub(r'^\s*[!>]?\s*\d+\s*','',l.rstrip()))
lo,hi=int(sys.argv[1]),int(sys.argv[2]); rx=sys.argv[3] if len(sys.argv)>3 else ''
R=[]
for a,L in D.items():
    if a in mt or a in skip or int(a,16)>=0xa1ff20: continue
    if os.path.exists('build/heron/uk/%s.cpp'%a) or os.path.exists('build/try/ti/done/%s.cpp'%a): continue
    n=len(L)*4
    if not lo<=n<=hi: continue
    t='|'.join(L)
    if rx and not re.search(rx,t): continue
    eh='_Unwind' in t; vec=len(re.findall(r'\|(lvx|stvx|vmadd|vperm|vspl)',t)); fl=len(re.findall(r'\|(lfs|stfs|fm)',t)); sw=t.count('.long'); 
    R.append((n,a,'E' if eh else '',vec,fl,sw,t.count('|bl ')))
R.sort()
print(len(R))
for r in R: print(*r)
