# sqm.py [-a]: map every Squirrel symbol to its address through calls and data of aligned functions; writes sqm.pkl {name: (addr, exact, score)}
import sys,struct,pickle,collections,difflib,re; sys.path.insert(0,'tools')
from beam import *
S='/tmp/claude-0/s/551377546439/scratchpad/'
import os; LIB=os.environ.get('LIB'); T,R_,res=pickle.load(open(S+(f'lib_{LIB}.pkl' if LIB else 'sqc.pkl'),'rb')); RG=[tuple(int(y,16) for y in x.split('-')) for x in os.environ.get('RG','9b8000-a20000,c40000-c80000').split(',')]; F=load_functions(); o=Original(); L_=__import__('lift')
fn={}                                     # name -> (file, words, {word index: symbol})
for n,r in R_.items():
    if isinstance(r,str): continue
    ob=Object(r); rel=collections.defaultdict(dict)
    for sec,l in ob.relocations.items():
        for off,t,x in l: rel[sec][off&~3]=(t,x)
    for f,sec,st,sz in ob.functions():
        w=struct.unpack(f'>{sz//4}I',ob.section_bytes(sec)[st:st+sz])
        fn.setdefault(f,(n,w,{(k-st)//4:v for k,v in rel[sec].items() if st<=k<st+sz}))
A=sorted(a for a in F if any(p<=a<q for p,q in RG) and F[a]%4==0); OW={a:struct.unpack(f'>{F[a]//4}I',o.read(a,F[a])) for a in A}
def key(x):                               # operation without registers
    op=x>>26
    if op==18: return op<<26
    if op in(32,14,48,50) and x>>16&31==2: return op<<26|2<<16
    if op==31: return op<<26|x&0x7ff
    if op in(16,10,11): return op<<26|(x&0xffff if op!=16 else 0)
    if x==0x60000000 or x==0xe8410028: return 1
    return op<<26|x&0xffff
OK={a:[key(x) for x in w] for a,w in OW.items()}; NK={f:[key(x) for x in v[1]] for f,v in fn.items()}
def exact(f,a):
    n,w,rl=fn[f]; q=OW[a]
    if len(w)!=len(q): return False
    for i,(x,y) in enumerate(zip(w,q)):
        if x==y: continue
        if i in rl: m={10:0x3fffffc}.get(rl[i][0],0xffff)
        elif i and x==0x60000000 and w[i-1]>>26 in(18,19) and y==0xe8410028: m=0xffffffff
        else: return False
        if (x^y)&~m: return False
    return True
byk=collections.defaultdict(list)
for a in A: byk[tuple(OK[a])].append(a)
M={}; votes=collections.defaultdict(collections.Counter)
for f in fn:
    c=[a for a in byk.get(tuple(NK[f]),[]) if exact(f,a)]
    if len(c)==1 and len(fn[f][1])>9: M[f]=c[0]
done=set(); R3={}
def align(f,a):
    if (f,a) not in R3:
        sm=difflib.SequenceMatcher(None,NK[f],OK[a],autojunk=False); R3[f,a]=(sm.ratio(),sm.get_matching_blocks())
    return R3[f,a]
for rnd in range(8):
    n0=len(M)
    for f,a in list(M.items()):
        if (f,a) in done or a not in OW: continue
        done.add((f,a)); r,bl=align(f,a)
        if r<.5: continue
        rl=fn[f][2]
        for i,j,k in bl:
            if k<3: continue
            for q in range(k):
                if fn[f][1][i+q]>>26==18 and i+q in rl and rl[i+q][0]==10:
                    x=OW[a][j+q]; d=x&0x3fffffc; d-=(d&0x2000000)<<1; votes[rl[i+q][1]][a+4*(j+q)+d]+=max(1,int(10*r))
    for s_,c in votes.items():
        if s_ in fn and s_ not in M and c: M[s_]=c.most_common(1)[0][0]
    if len(M)==n0: break
# twins: the copies of a constructor or destructor, in emission order (C2, C1; D2, D0, D1)
G=collections.defaultdict(list)
for f in fn:
    g=re.sub(r'(?<=[a-zA-Z0-9_])C[12]E(?=\w)','C#E',f); g=re.sub(r'D[12]Ev$','D#Ev',g)
    if g!=f: G[g].append(f)
for g,l in G.items():
    l.sort(key=lambda f:-int(re.search(r'[CD]([12])E\w+$',f)[1]) if re.search(r'[CD]([12])E\w+$',f) else 0)
    c=sorted({a for f in l for a in byk.get(tuple(NK[f]),[]) if exact(f,a)})
    known={M[f] for f in l if f in M}
    if len(c)>=2 and known&set(c):
        k=min(known&set(c)); c=sorted(c,key=lambda a:abs(a-k))[:len(l)]; c.sort()
        for f,a in zip(l,c): M[f]=a
# order: the linker kept each file's functions in our object's order
import bisect
seqs={}
for n,r in R_.items():
    if isinstance(r,str): continue
    ob=Object(r); weak={x['name'] for x in ob.symbols if x['bind']==2} if 'bind' in ob.symbols[0] else set()
    seqs[n]=[f for f,sec,st,sz in sorted(ob.functions(),key=lambda x:(x[1],x[2]))]
for _ in range(3):
    for n,l in seqs.items():
        i=0
        while i<len(l):
            if l[i] in M or fn[l[i]][0]!=n: i+=1; continue
            j=i
            while j<len(l) and l[j] not in M: j+=1
            lo=next((M[f] for f in reversed(l[:i]) if fn[f][0]==n and f in M),None); hi=next((M[f] for f in l[j:] if fn[f][0]==n and f in M),None)
            if hi and not lo: lo=hi-600
            if lo and hi and lo<hi:
                p=lo
                for f in l[i:j]:
                    c=[a for a in byk.get(tuple(NK[f]),[]) if exact(f,a) and p<a<hi and a not in M.values()]
                    if c: M[f]=p=min(c)
            i=j
ext={s_:c.most_common(1)[0][0] for s_,c in votes.items() if s_ not in fn}
out={f:(a,exact(f,a),align(f,a)[0],fn[f][0],4*len(fn[f][1])) for f,a in M.items() if a in OW}
pickle.dump((out,ext),open(S+(f'libm_{LIB}.pkl' if LIB else 'sqm.pkl'),'wb'))
ex={v[0] for v in out.values() if v[1]}; m={int(l[:8],16) for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
print(len(fn),'names, mapped',len(out),'exact addresses',len(ex),'new',len(ex-m),'bytes',sum(F[a] for a in ex-m))
if '-x' in sys.argv: print({k:'%x'%v for k,v in ext.items()})
for f,v in sorted(out.items(),key=lambda x:x[1][0]):
    if not v[1]: print('%08x'%v[0],v[3][2:],f[:56],round(v[2],2),v[4],F[v[0]])
