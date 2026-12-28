"""bpo.py MAXSCORE [ADDR...]: base pointers through an inline accessor (`char* bp() { return (char*)this; }`): fixes `add rD,base,offset` order."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
H='static inline char* bpc_(const void* p) { return (char*)p; } static inline __SIZE_TYPE__ bpu_(const void* p) { return (__SIZE_TYPE__)p; } static inline char* bpn_(const void* p) { char* q = (char*)p; return q; }\n'
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
X=re.compile(r'\((char|u8|int|u32|u64|s8|unsigned char|unsigned int) ?(\*?)\) ?\(?(\w+|&\w+(?:->\w+)*)\)? \+ ')
Y=re.compile(r'(?<![\w>.\)])(\w+(?:->\w+)*) \+ (?=\w)')
Z=re.compile(r'(?<![\w>.\)])(\w+(?:->\w+)*)\[(?!\])')
def var(t):
    j=t.index('\n',t.rindex('#include'))+1 if '#include' in t else 0; b=max(t.rfind('fn_@A('),0)
    out=[]
    for m in X.finditer(t):
        if m.start()<j: continue
        for r in ('(%s%s)bpc_(%s) + ','(%s%s)bpu_(%s) + ','(%s%s)bpn_(%s) + '):
            out.append(t[:j]+H+t[j:m.start()]+r%(m.group(1),m.group(2),m.group(3))+t[m.end():])
    for m in Z.finditer(t):
        if m.start()<b: continue
        n=m.group(1)
        out.append(t[:j]+H+t[j:m.start()]+'((__typeof__(&%s[0]))bpc_(%s))['%(n,n)+t[m.end():])
    a=re.sub(X,lambda m:'(%s%s)bpc_(%s) + '%m.groups(),t[j:]); out.append(t[:j]+H+a)
    return out[:120]
def one(J):
    a,p=J; t=open(p).read(); b=b0=sc(t); best=t
    if b in (0,9.0): return a,b,b
    for _ in range(3):
        n=b
        for x in var(best):
            z=sc(x.replace(H+H,H))
            if z<n-1e-6: n=z; bx=x
            if z==0: break
        if n<b: b=n; best=bx.replace(H,'',bx.count(H)-1)
        else: break
        if b==0: break
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
    return a,b0,b
if __name__=='__main__':
    mx=float(sys.argv[1]); W=set(sys.argv[2:]); J=[]
    for l in open('/tmp/claude-0/allsc.txt'):
        f=l.split()
        if 0<float(f[0])<=mx and (not W or f[1] in W) and not os.path.exists('build/try/ti/done/%s.cpp'%f[1]): J.append((f[1],f[3]))
    with Pool(int(os.environ.get('N','2'))) as p:
        for r in p.imap_unordered(one,J):
            if r[2]<r[1]: print('%s %.3f -> %.3f'%r,flush=True)
    print('done',len(J))
