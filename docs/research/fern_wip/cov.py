import re,glob,collections
W=[]
for f in glob.glob('build/beam/*.txt')+glob.glob('/tmp/claude-0/s/551377546439/scratchpad/*.o'):
    for l in open(f,errors='ignore'):
        m=re.match(r'([0-9a-f]{8})\b.*?\[(.*)\]\s*$',l)
        if not m: continue
        h=l[:l.index('[')]
        if re.search(r'(-> *0\b|\b0 *$|MATCH)',h.strip()): W.append((m.group(1),frozenset(re.split(r'[ ,]+',m.group(2).strip()))-{''}))
W=list(dict(W).items()); print(len(W)); left=[s for _,s in W]; chosen=[]
C=collections.Counter(x for _,s in W for x in s); print(C.most_common(25))
S=set()
while len(S)<min(100,len(C)):
    # add form that completes most sets, tie by frequency
    best=max((x for x in C if x not in S),key=lambda x:(sum(1/len(s-S) for s in left if s-S and x in s)))
    S.add(best); chosen.append(best)
    if len(S)%10==0: print(len(S),sum(s<=S for _,s in W))
print(','.join(chosen))
