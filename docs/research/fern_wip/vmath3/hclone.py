import pickle,struct,os,re,sys,glob; from h69 import *; from common import *
o=Original();FN=load_functions(); H=os.environ['S']+'/hand/'
M={int(l[:8],16) for l in open('/home/user/land/build/check_base10.log') if ' MATCH' in l}
src={}
for f in glob.glob(H+'*.cpp'):
    t=open(f).read(); d=re.findall(r'fn_([0-9a-f]{8})\([^;{}]*\) *\{',t)
    n=re.search(r'_([0-9a-f]{8})\.cpp',f)
    if n and (len(d)==1 or d and '_00' in f): src[int(n[1],16)]=(f,t)
def words(a): return struct.unpack('>%dI'%(FN[a]//4),o.read(a,FN[a]//4*4))
def tgt(a,i,w):
    x=w&0x3fffffc; x=x-0x4000000 if x&0x2000000 else x
    return a+4*i+x
done=0
for v in pickle.load(open(os.environ['S']+'/fam2.pkl','rb')):
    s=[a for a in v if a in src and a in M]; v=[a for a in v if a in M or not glob.glob(H+f'*_{a:08x}.cpp')]
    if not s: continue
    s=s[0]; f,t=src[s]; ws=words(s)
    for a in v:
        if a in M: continue
        wa=words(a); names={}; imm={}
        for i,(x,y) in enumerate(zip(ws,wa)):
            if x==y: continue
            if x>>26==18: 
                p,q=tgt(s,i,x),tgt(a,i,y)
                if x&1: names[f'{p:08x}']=f'{q:08x}'
            elif (x>>16&31)!=2 and x>>26 in (*range(7,16),24,25,26,27,28,29) or x>>26>=32 and (x>>16&31)!=2: imm[x&0xffff]=y&0xffff
        u=re.sub(r'(fn|stub)_([0-9a-f]{8})',lambda m:m[1]+'_'+(f'{a:08x}' if int(m[2],16)==s else names.get(m[2],m[2])),t)
        T={'asis':u}
        if imm:
            T['imm']=re.sub(r'(?<![\w.])(\d+)(?![\w.])',lambda m:str(imm.get(int(m[1]),int(m[1]))),u)
            sh={p:q-p for p,q in imm.items()}   # member offsets: shift every padding
            for d in set(sh.values()): T[f'pad{d}']=re.sub(r'(char \w+\[)(\d+)\]',lambda m:f'{m[1]}{int(m[2])+d}]' if int(m[2])+d>0 else m[0],u,count=1)
            for p,q in imm.items():
                T[f'one{p}']=re.sub(rf'(?<![\w.]){p}(?![\w.])',str(q),u)
        r=sorted(E3(a,T))[0]; cur=T[r[1]]
        for rnd in range(9):
            if r[0]==0: break
            T={}; d0={q-p for p,q in imm.items()}; ds=d0|{x-y for x in d0 for y in d0}-{0}; vals=set(imm.values())
            for k,m in enumerate(re.finditer(r'(?<![\w.])(\d+)(?![\w.])',cur)):
                n=int(m[1]); ch={n+d for d in ds if n>3}|({imm[n]} if n in imm else set())|(vals if n in imm.values() or n in imm else set())
                for z in ch:
                    if z>=0 and z!=n: T[f'g{k}_{z}']=cur[:m.start()]+str(z)+cur[m.end():]
            if not T: break
            r2=sorted(E3(a,T))[0]
            if r2[0]>=r[0]:
                L=list(re.finditer(r'(?<![\w.])(\d+)(?![\w.])',cur)); T={}
                for k,m in enumerate(L):
                    for m2 in L[k+1:k+4]:
                        for x in ds|{0}:
                            for y in ds:
                                n1,n2=int(m[1])+x,int(m2[1])+y
                                if n1>0 and n2>0 and int(m2[1])>0: T[f'p{k}_{m2.start()}_{n1}_{n2}']=cur[:m.start()]+str(n1)+cur[m.end():m2.start()]+str(n2)+cur[m2.end():]
                if not T or len(T)>3500: break
                r2=sorted(E3(a,T))[0]
                if r2[0]>=r[0]: break
            r=r2; cur=T[r[1]]
        T[r[1]]=cur
        if r[0]==0: open(os.path.dirname(f)+'/'+os.path.basename(f).rsplit('_',1)[0]+f'_{a:08x}.cpp','w').write(T[r[1]]); done+=1
        else: print(f'{a:08x} of {s:08x}',r[0],r[1],imm,names if len(names)<4 else len(names))
print('done',done)
