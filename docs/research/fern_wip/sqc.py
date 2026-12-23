# sqc.py [FILE...]: compile the Squirrel sources, score each function against the original: nearest by masked words
import sys,subprocess,struct,pickle,collections; sys.path.insert(0,'tools')
from beam import *
S='/tmp/claude-0/s/551377546439/scratchpad/'; Q=Path(S+'sq2')
names=sys.argv[1:] or ['sqapi','sqbaselib','sqclass','sqcompiler','sqdebug','sqfuncstate','sqlexer','sqmem','sqobject','sqstate','sqtable','sqvm','sqstdaux','sqstdblob','sqstdio','sqstdmath','sqstdrex','sqstdstream','sqstdstring','sqstdsystem']
D=[x for x in names if x.startswith('-')]; names=[x for x in names if x[0]!='-']; T={}
for n in names:
    p=subprocess.run(['cpp','-P','-nostdinc','-undef','-D__GNUC__=4','-D__GNUC_MINOR__=1','-D__SIZE_TYPE__=unsigned int','-D__PTRDIFF_TYPE__=int',f'-I{Q}/inc',f'-I{Q}/sys',*[x for x in D if x[:2]=='-D'],f'{Q}/src/{n}.cpp'],capture_output=True,text=True)
    if p.returncode: print(n,[l for l in p.stderr.split(chr(10)) if 'error' in l][:2]); continue
    T[n]=p.stdout
R_=compile_texts(T,{n:['-O2']+[x for x in D if x[:2]!='-D'] for n in T})
F=load_functions(); o=Original(); A=[a for a in F if (0x9b0000<=a<0xa20000) and F[a]%4==0]
def sh(b,rel=()):
    w=struct.unpack(f'>{len(b)//4}I',b); r=[]
    for i,x in enumerate(w):
        op=x>>26
        if op==18: x=op<<26
        elif op in(32,14,50,48) and (x>>16&31)==2: x&=0xffff0000
        r.append(x)
    return r
OW={a:sh(o.read(a,F[a])) for a in A}; res={}
for n,r in R_.items():
    if isinstance(r,str): print(n,r[:900]); continue
    ob=Object(r)
    for f,sec,st,sz in ob.functions():
        if sz<16: continue
        w=sh(ob.section_bytes(sec)[st:st+sz]); ex=[a for a in A if OW[a]==w]
        c=collections.Counter(w); L=len(w)
        near=ex or sorted((a for a in A if abs(len(OW[a])-L)<=L*.5+3),key=lambda a:-2*sum((c&collections.Counter(OW[a])).values())/(L+len(OW[a])))[:1]
        q=0 if not near else 1.0 if ex else 2*sum((c&collections.Counter(OW[near[0]])).values())/(L+len(OW[near[0]]))
        res[n,f]=(q,sz,near[:4],[F[a] for a in near[:1]])
pickle.dump((T,R_,res),open(S+'sqc.pkl','wb'))
#print(len(res),'functions; exact',sum(v[0]==1 for v in res.values()),'bytes',sum(v[1] for v in res.values() if v[0]==1))
#for k,v in sorted(res.items(),key=lambda x:-x[1][0])[:int(1e9) if '-a' in D else 40]: print(k[0],k[1][:60],round(v[0],2),v[1],*v[3],*['%08x'%a for a in v[2]])
