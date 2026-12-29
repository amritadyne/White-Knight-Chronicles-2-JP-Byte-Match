import re,os,glob,collections
D={};c=None
for l in open('build/heron/LLall.txt'):
    if l.startswith('== '): c=l.split()[1]; D[c]=[]
    else: D[c].append(re.sub(r'^\s*>?\s*\d+ ','',l).strip())
mt=set(open('/tmp/claude-0/s/mt').read().split()); done={os.path.basename(p)[:8] for p in glob.glob('build/try/ti/done/*.cpp')}
have={os.path.basename(p)[:8] for p in glob.glob('build/heron/uk/*.cpp')}
skip=set(open('build/heron/skip.txt').read().split())
G=collections.defaultdict(list)
for k,v in D.items():
    if k in mt or k in done or int(k,16)>=0xa1ff20 or k in skip: continue
    G[tuple(re.sub(r'\b0[01][0-9a-f]{6}\b','X',x) for x in v)].append(k)
R=[(len(k)*4*len(v),v,any(x in have for x in v),'_Unwind' in ' '.join(k)) for k,v in G.items() if len(v)>1]
R.sort(key=lambda r:r[0]//len(r[1]))
for r in R: print(r[0]//len(r[1]),'EH' if r[3] else '--','D' if r[2] else ' ',*r[1])
