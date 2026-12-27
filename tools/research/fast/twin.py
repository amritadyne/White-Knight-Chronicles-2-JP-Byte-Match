"""Type twins: a pointer read through two types keeps two registers.
twin.py [-t SECS] ADDR=FILE ...   FL=-O2|-O3 in the environment."""
import sys,re,os,random,time
import fx
from fx import *
import bat
S=os.environ['S']
def split(src):
    src=re.sub(r'\n// as.*','',src)
    best=None
    for m in re.finditer(r'(?m)^(?!struct|static|extern|typedef|inline|template|class|enum|#)([\w :\*&]*?\b(f|fn_\w+)\(([^()]*)\)) *\{',src): best=m
    if not best:
        for m in re.finditer(r'(?m)([\w:\*& ]+?\b(f)\(([^()]*)\)) *\{',src): best=m
    i=best.end(); d=1; j=i
    while d: d+={'{':1,'}':-1}.get(src[j],0); j+=1
    return src[:best.start()],best.group(1),best.group(3),src[i:j-1],src[j:]
def cands(src,n=500,seed=1):
    pre,sig,par,body,post=split(src); R=random.Random(seed); P=[]
    for p in [x.strip() for x in par.split(',')]:
        m=re.match(r'(?:const )?(?:struct )?(\w+) ?\* ?(?:const )?(\w+)$',p)
        if m: P.append((p,m[1],m[2],'P'))
    for m in re.finditer(r'(?<![\w.>])(\w+)\* ?(?:const )?(\w+) = ([^;]*);',body):
        if m[1] not in ('return',): P.append((m[0],m[1],m[2],'L'))
    prim={'u8','u16','u32','u64','s8','s16','s32','s64','char','int','void','float'}
    P=[x for x in P if x[1] not in prim]
    out=[]; seen=set()
    if not P: return []
    for _ in range(n*3):
        b=body; s=sig; decl=''; tw=''
        k=1 if R.random()<.6 else 2
        for (p,ty,nm,kind) in R.sample(P,min(k,len(P))):
            if not re.search(r'struct %s\b[^;{]*\{'%ty,pre): continue
            t2=ty+'_tw'
            if 'struct %s '%t2 not in tw: tw+='struct %s : %s {};\n'%(t2,ty)
            q=nm+'_q'; pr=R.choice((.15,.3,.5,.7,.9))
            if kind=='L':
                at=b.find(p); 
                if at<0: continue
                at+=len(p)
            else: at=0
            head,tail=b[:at],b[at:]
            mode=R.random()
            tail=re.sub(r'"[^"]*"|(?<![\w.>&])%s\b(?!\s*=[^=])'%nm,lambda m:q if m[0]==nm and R.random()<pr else m[0],tail)
            if re.search(r'(?<![\w.>])%s\s*(=[^=]|\+\+)|\+\+%s\b'%(nm,nm),tail): continue
            ins=' %s* %s = (%s*)%s;'%(t2,q,t2,nm)
            if kind=='P' and mode<.35:
                s=s.replace(p,p.replace(ty,t2,1),1); ins=' %s* %s = %s;'%(ty,q,nm)
            if kind=='P' and R.random()<.3:   # place after the first statement
                m=re.match(r'\s*(if \([^{}]*?\) return[^;]*;|[^;{}]*;)',tail)
                if m and q not in m[0]: tail=m[0]+ins+tail[m.end():]
                else: tail=ins+tail
            else: tail=ins+tail
            b=head+tail
        x=pre+tw+s+' {'+b+'}'+post
        if tw and x not in seen: seen.add(x); out.append(x)
        if len(out)>=n: break
    return out
def go(a,src,secs):
    t=time.time(); src=re.sub(r'\n// as.*','',src)
    r,O=bat.score(a,[src+'\n// as ._Z1f 0']); b0=best=r[0]; sd=0; bo=O[0]; stall=0
    while time.time()-t<secs and best and stall<3:
        sd+=1; L=cands(src if stall else bs if sd>1 else src,300,sd)
        if not L: break
        r,O=bat.score(a,[x+'\n// as ._Z1f 0' for x in L]); i=min(range(len(L)),key=lambda i:r[i])
        if r[i]<best: best=r[i]; bs=L[i]; bo=O[i]; stall=0; src=bs
        else: stall+=1; bs=src
    print(a,b0,'->',best,flush=True)
    if best<b0:
        open(S+'/keep/tw_%s.cpp'%a,'w').write(src)
        if best: bat.show(a,bo,500)
        else:
            F.clear(); add(a,[src]); sys.argv=sys.argv[:1]; run(10)
if __name__=='__main__':
    A=sys.argv[1:]; secs=60
    if A[0]=='-t': secs=float(A[1]); A=A[2:]
    for x in A:
        a,f=x.split('=')
        try: go(a,open(f).read(),secs)
        except Exception as e: print(a,'ERR',repr(e)[:200],flush=True)
