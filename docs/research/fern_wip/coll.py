import pickle,re,glob,sys
S='/tmp/claude-0/s/551377546439/scratchpad/'
m={int(l[:8],16) for l in open('/home/user/land/build/check.log') if re.search(r'\bMATCH\b',l)}
D={}
for f in glob.glob(S+'near*.pkl')+glob.glob(S+'cp*.pkl')+glob.glob(S+'ct*.pkl')+glob.glob(S+'cu*.pkl')+glob.glob(S+'t10*.pkl')+glob.glob('build/beam/*.pkl')+['build/beam/'+x for x in ()]:
    try: d=pickle.load(open(f,'rb'))
    except Exception: continue
    if isinstance(d,dict):
        for a,x in d.items():
            if isinstance(a,int) and a not in m and isinstance(x,tuple) and len(x)>=3 and isinstance(x[-2],str) and 'fn_%08x('%a in x[-2]: D[a]=tuple(x[-3:])
pickle.dump(D,open(sys.argv[1],'wb')); print(len(D))
