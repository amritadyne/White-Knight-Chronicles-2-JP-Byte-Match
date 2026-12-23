import pickle,glob,re,sys,collections
S='/tmp/claude-0/s/551377546439/scratchpad/'; sys.path.insert(0,'tools')
from common import load_functions
F=load_functions(); D={}
for i in glob.glob(S+'lat*.pkl'): D.update(pickle.load(open(i,'rb')))
m={l[:8] for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
w={'%08x'%a for a in pickle.load(open(S+'w6.pkl','rb'))}
N={}
for f in [x for x in glob.glob(S+'near*.near') if 'xx' not in x]+glob.glob(S+'ct*.near')+glob.glob('build/beam/*.near'):
    try: d=pickle.load(open(f,'rb'))
    except Exception: continue
    for a,v in d.items():
        if isinstance(v,tuple) and (a not in N or v[0]<N[a][0]): N[a]=v
L=[a for a,z in F.items() if a<0xbd0000 and z<=int(sys.argv[1]) and '%08x'%a not in m and '%08x'%a not in w]
nl=[a for a in L if a not in D]
print(len(L),'not lifted',len(nl)); B=collections.Counter()
for a in L:
    if a in D: s=N.get(a,(99999,))[0]; B[next((k for k in (0,10,30,60,100,150,200,300,500,99998) if s<=k),'none')]+=1
print(B); pickle.dump({a:N[a] for a in L if a in N},open(S+'al.near','wb')); open(S+'al.nl','w').write('\n'.join('%08x'%a for a in nl)); open(S+'al.lst','w').write('\n'.join('%08x'%a for a in sorted(L,key=lambda a:N.get(a,(1<<20,))[0]) if a in D))
