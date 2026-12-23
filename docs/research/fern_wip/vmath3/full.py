import pickle,os,sys,subprocess
S=os.environ['S']; r=pickle.load(open(S+'/vl.pkl','rb'))
for q in sys.argv[1:]:
    a=int(q,16); c=[(v,len(x),k,x) for (b,k),(v,x,e) in r.items() if b==a and not e]
    v,_,k,x=min(c); x=x[x.index('#include "wkc2.h"')+17:]; print('==',q,v,k); print(x.replace('(vector float){0, 0, 0, 0}','Z').replace('(vector float){0.0f, 0.0f, 0.0f, 0.0f}','Z').replace('\n\n','\n').replace('extern "C" {\n','')[:2600])
    open('build/try/ke/w.cpp','w').write(min(c)[3]); o=subprocess.run(['python3','tools/try.py','build/try/ke/w.cpp','-d'],capture_output=True,text=True).stdout
    print('\n'.join(l[:104] for l in o.split('\n') if l[:1] in '!~' and 'TOC16' not in l and ' bl ' not in l)[:2600])
