import re,os
sz={}
for l in open('build/heron/LLall.txt'):
    if l.startswith('== '): p=l.split(); sz[p[1]]=int(p[2])
done={f[:8] for f in os.listdir('build/try/ti/done')}|set(l.split()[0] for l in open('build/heron/b'))|set(open('build/heron/skip.txt').read().split())
hand={f[:8] for d in ('uk','uh') for f in os.listdir('build/heron/'+d)}
nm={l.split()[1][-12:-4]:l.split()[0] for l in open('/tmp/claude-0/nm.txt')}
R=[]
m=set(re.findall(r'^\s*MATCH\s+(\w+)|^MATCH.*?([0-9a-f]{8})',open('build/check.log').read(),re.M))
ck=open('build/check.log').read()
mt=set(re.findall(r'\b([0-9a-f]{8})\b[^\n]*',"\n".join(l for l in ck.split('\n') if 'MATCH' in l and 'MIS' not in l)))
for a,s in sorted(sz.items(),key=lambda x:x[1]):
    if a in done or a in mt or int(a,16)>=0xa1ff20: continue
    R.append((s,a,'H' if a in hand else '-',nm.get(a,'none')))
open('/tmp/claude-0/op.txt','w').write('\n'.join('%d %s %s %s'%r for r in R)+'\n')
import collections
for lo,hi in ((0,20),(20,30),(30,40),(40,60),(60,100),(100,200),(200,9999)):
    q=[r for r in R if lo<=r[0]//4<hi]; print(lo,hi,len(q),'no hand',sum(r[2]=='-' for r in q),'none',sum(r[3]=='none' for r in q))
