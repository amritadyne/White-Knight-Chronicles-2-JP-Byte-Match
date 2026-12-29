import re,sys,os
mt=set(open('/tmp/claude-0/s/mt').read().split()); sk=set(open('build/heron/skip.txt').read().split())
done={f[:-4] for f in os.listdir('build/try/ti/done')}
pat=sys.argv[1]; c=None; B={}; Z={}
for l in open('build/heron/LLall.txt'):
    if l.startswith('== '): p=l.split(); c=p[1]; Z[c]=int(p[2]); B[c]=[]
    else: B[c].append(l)
R=[(Z[a],a,len(re.findall(pat,''.join(B[a]))),'E' if '_Unwind_Resume' in ''.join(B[a]) else '-','D' if os.path.exists(f'build/heron/uk/{a}.cpp') else '') for a in B if a not in mt and a not in sk and a not in done and int(a,16)<0xa1ff20 and re.search(pat,''.join(B[a]))]
R.sort()
for r in R: print(*r)
print(len(R),sum(r[0] for r in R))
