# mlv.py [ADDR...]: wrap default-constructed members in 0-3 empty derived levels (register of stores in member ctors)
import os,re,sys,glob,bat,kp,itertools,random
from concurrent.futures import ProcessPoolExecutor
S=os.environ['S']
def structs(s):
    for m in re.finditer(r'struct (\w+)( : [\w, <>]+?)? \{',s):
        d=0;j=m.end()-1
        while j<len(s):
            if s[j]=='{': d+=1
            if s[j]=='}':
                d-=1
                if d==0: break
            j+=1
        yield m,m.end(),j
def sites(s):
    ct={m[1] for m,b,e in structs(s) if re.search(r'(?<![~\w])%s\(\) *[:{]'%m[1],s[b:e])}
    R=[]
    for m,b,e in structs(s):
        for d in re.finditer(r'(?<=[ ;}{])([A-Z]\w*)(<[\w *,]+>)? (\w+(?:, \w+)*);',s[b:e]):
            if d[1] in ct and s[b:e][:d.start()].count('{')==s[b:e][:d.start()].count('}'): R.append((m.start(),b+d.start(),b+d.end(),d[1]+(d[2] or ''),d[3].split(', ')))
    return R
def gen(s):
    R=sites(s); mem=[(r,n) for r in R for n in r[4]]
    if not mem: return []
    P=list(itertools.product(range(4),repeat=len(mem))) if len(mem)<=3 else [tuple(random.choice([0,0,1,2,3]) for _ in mem) for _ in range(80)]
    O=[]
    for p in P:
        t=s
        for r in sorted(R,key=lambda r:-r[1]):
            W='';D=''
            for n in r[4]:
                k=p[mem.index((r,n))]; ty=r[3]
                for i in range(k): nm='W%d_%s_%d'%(r[1],n,i); W+='struct %s : %s { %s() {} }; '%(nm,ty,nm); ty=nm
                D+='%s %s; '%(ty,n)
            t=t[:r[1]]+D.strip()+t[r[2]:]
            t=t[:r[0]]+W+t[r[0]:]
            # template owners: give up (names stay valid only for plain structs)
        O.append(t)
    return O
def go(a):
    try:
        s=open(S+'/keep/hj_%s.cpp'%a).read(); O=gen(s)
        if not O: return a,0,0,s
        r=[]
        for i in range(0,len(O),32): r+=bat.score(a,O[i:i+32],w=1)[0]
        k=min(range(len(r)),key=lambda i:r[i]); return a,r[0],r[k],O[k]
    except Exception as e: return a,-1,-1,str(e)
if __name__=='__main__':
    done={os.path.basename(f)[:8] for f in glob.glob(S+'/hkok/*.cpp')}|{os.path.basename(f)[4:12] for f in glob.glob(S+'/gm/hk3_*.cpp')}
    A=sys.argv[1:] or [f[-12:-4] for f in sorted(glob.glob(S+'/keep/hj_*.cpp')) if f[-12:-4] not in done]
    n=0
    with ProcessPoolExecutor(4) as p:
        for a,x,y,s in p.map(go,A):
            n+=x>0
            if y<x: print(a,x,'->',y,flush=True); (y==0 and kp.keep(a,s)) or open(S+'/keep/hj_%s.cpp'%a,'w').write(s)
            if x<0: print(a,s[:100])
    print(len(A),n)
