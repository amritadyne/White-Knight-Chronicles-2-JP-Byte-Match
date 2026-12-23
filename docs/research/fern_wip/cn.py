# cn.py REGEX: unmatched functions whose best near state or lift contains it; counts of the matched texts
import pickle,glob,re,sys,collections
S='/tmp/claude-0/s/551377546439/scratchpad/'
m={l[:8] for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
D={}
for i in glob.glob(S+'lat*.pkl'): D.update({a:v[1] for a,v in pickle.load(open(i,'rb')).items()})
r=re.compile(sys.argv[1]); C=collections.Counter(); L=[]
for a,c in D.items():
    if '%08x'%a in m: continue
    f=r.findall(c)
    if f:
        L.append(a)
        for x in set(f): C[x if isinstance(x,str) else ' '.join(x)]+=1
print(len(L),C.most_common(12)); open(S+'cn.lst','w').write('\n'.join('%08x'%a for a in sorted(L)))
