import pickle,os,sys,subprocess,re
p=[x for x in ('vl.pkl1','vl.pkl') if os.path.exists(os.environ['S']+'/'+x)]
r={}
for x in reversed(p): r.update(pickle.load(open(os.environ['S']+'/'+x,'rb')))
for a in sys.argv[2:]:
    a=int(a,16); c=sorted((v[0],k,v[1],v[2]) for (b,k),v in r.items() if b==a)
    if not c: print('%08x none'%a); continue
    v,k,x,e=c[0]; f='build/try/kc/s_%08x.cpp'%a; open(f,'w').write(x); print('== %08x %s %s %s'%(a,v,k,e))
    print('\n'.join(l[:260] for l in x[re.search(r'^(?!extern).*\bfn_%08x\('%a,x,re.M).start():].split('\n')[:24]))
    print('\n'.join(l[:108] for l in subprocess.run([sys.executable,'tools/try.py',f,'-d'],capture_output=True,text=True).stdout.split('\n')[1:] if not l.startswith('  '))[:int(sys.argv[1])*108])
