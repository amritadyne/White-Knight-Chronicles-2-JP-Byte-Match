"""db.py MAXSCORE [ADDR...]: derived-to-base pointer copies. `struct D : D0 { }`, callees take D0*: the conversion makes GCC keep a
second copy of the pointer (an unexplained `mr r31,r30` and a second clrldi). Tries every pointer variable of the function and every
statement after which the converted pointer is used. N= workers, LO= lower bound."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
def main_at(t):
    m=re.search(r'// for: (\w+)',t); 
    ms=[m2 for m2 in re.finditer(r'fn_(?:%s|@A)\(([^;{}]*)\)\s*\{'%(m[1] if m else '@A'),t)]
    return ms[-1] if ms else None
def close(t,i):
    n=0
    for j in range(i,len(t)):
        if t[j]=='{': n+=1
        elif t[j]=='}':
            n-=1
            if n==0: return j
    return len(t)
def var(t):
    m=main_at(t)
    if not m: return []
    b0=m.end()-1; b1=close(t,b0); body=t[b0:b1+1]; pre=t[:m.start()]; out=[]
    vs=[(x[1],x[2]) for x in re.finditer(r'(?:^|, )(?:const )?(?:struct )?(\w+)\* ?(\w+)',m[1])]+[(x[1],x[2]) for x in re.finditer(r'(?<=[;{}] )(\w+)\* (\w+) =',body)]
    for T,v in vs:
        if T in ('void','char','u8','u16','u32','s16','s8','int','float','u64'): continue
        if len(re.findall(r'\b%s\b'%v,body))<2: continue
        N=T+'_0'
        d=re.search(r'struct %s \{'%T,pre)
        if d:
            e=close(pre,d.end()-1); k=pre.find(';',e)
            if k<0 or pre[e+1:k].strip(): continue
            p2=pre[:d.start()]+'struct %s '%N+pre[d.end()-1:k+1]+' struct %s : %s { };'%(T,N)+pre[k+1:]
        else:
            f=re.search(r'struct %s;'%T,pre)
            if not f: continue
            p2=pre[:f.start()]+'struct %s { }; struct %s : %s { };'%(N,T,N)+pre[f.end():]
        i=p2.find('#include "wkc2.h"')+len('#include "wkc2.h"'); p2=p2[:i]+' struct %s; '%N+p2[i:]
        # parameter lists of declared functions
        p3=re.sub(r'(\w+\()((?:[^(){};]|\([^(){};]*\))*)(\))(?= ?(?:;|\{|throw|__attr))',lambda q:q[1]+re.sub(r'\b%s\*'%T,N+'*',q[2])+q[3],p2)
        if p3==p2: continue
        hd=t[m.start():m.end()-1]
        out.append(p3+hd+t[b0:])
        for s in re.finditer(r'[;{}] ',body):
            a=s.end()
            h=body[:a]
            if h.count('(')!=h.count(')'): continue
            if not re.search(r'\b%s\b'%v,h) and v not in m[1]: continue
            # end of the enclosing block
            n=0; j=a
            while j<len(body):
                if body[j]=='{': n+=1
                elif body[j]=='}':
                    n-=1
                    if n<0: break
                j+=1
            seg=body[a:j]
            if not re.search(r'\b%s\b'%v,seg) or re.search(r'\b%s (?:=|\+=)|\b%s\+\+'%(v,v),seg): continue
            if re.match(r'else\b',seg): continue
            out.append(p3+hd+body[:a]+'%s* %s_b = %s; '%(N,v,v)+re.sub(r'(?<![.>\w])%s\b'%v,v+'_b',seg)+body[j:]+t[b1+1:])
    return out[:160]
def one(J):
    a,p=J; t=open(p).read(); b=b0=sc(t); best=t
    if b in (0,9.0): return a,b,b
    for r in range(2):
        n=b
        for x in var(best):
            z=sc(x)
            if z<n-1e-6: n=z; bx=x
            if z==0: break
        if n<b: b=n; best=bx
        else: break
        if b==0: break
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
    return a,b0,b
if __name__=='__main__':
    mx=float(sys.argv[1]); W=set(sys.argv[2:]); J=[]
    for l in open('/tmp/claude-0/allsc.txt'):
        f=l.split(); p='build/heron/uk/%s.cpp'%f[1]
        if float(os.environ.get('LO','0'))<float(f[0])<=mx and (not W or f[1] in W) and not os.path.exists('build/try/ti/done/%s.cpp'%f[1]): J.append((f[1],p if os.path.exists(p) else f[3]))
    for w in W:
        if w not in [j[0] for j in J] and os.path.exists('build/heron/uk/%s.cpp'%w): J.append((w,'build/heron/uk/%s.cpp'%w))
    print(len(J),flush=True)
    with Pool(int(os.environ.get('N','2'))) as p:
        for r in p.imap_unordered(one,J):
            if r[2]<r[1]: print('%s %.3f -> %.3f'%r,flush=True)
    print('done',len(J))
