import sys,pickle,os,subprocess,re
r=pickle.load(open(os.environ['S']+'/'+sys.argv[1],'rb')); n=int(sys.argv[2])
for w in sys.argv[3:]:
    a=int(w,16); v,k,x=min((v[0],k[1],v[1]) for k,v in r.items() if k[0]==a)
    open('build/try/ke/sh2.cpp','w').write(x); print('==',w,v,k); i=x.index('extern "C" {'); print('\n'.join(l for l in x[i+13:].split('\n') if l.strip() and 'pad_' not in l and 'noinline' not in l)[-1500:])
    q=subprocess.run(['python3','tools/try.py','build/try/ke/sh2.cpp','-d'],capture_output=True,text=True).stdout
    print('\n'.join([l[:108] for l in q.split('\n') if l[:1] in '!~'][:n]))
