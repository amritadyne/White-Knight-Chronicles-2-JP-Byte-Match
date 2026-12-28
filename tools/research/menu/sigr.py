"""sigr.py MAXSCORE [ADDR...]: give each callee in a near miss other return types (its matched source's first): bool/u8/int/u32/s8/u16/void*."""
import sys; import os
exec(open('build/heron/sig.py').read().split("if __name__")[0])
INT=['int','u32','bool','u8','s8','u16','s16','s64','u64','char']
def rets(t,x,r):
    """swap the declared return type of fn_x/stub_x/ext_x"""
    o=t; n=0
    def f(m):
        nonlocal n
        n+=1; return m.group(1)+r+' '+m.group(3)
    o=re.sub(r'((?:^|[;{}"]|static|extern|inline)\s*)(int|u32|bool|u8|s8|u16|s16|s64|u64|char|unsigned int|unsigned char)((?:\s*__attribute__\(\(noinline\)\))?\s+(?:fn|stub|ext)_%s\()'%x,f,t)
    return o if n and o!=t else None
def one(j):
    a,p=j; t=open(p).read(); b=b0=sc(t); best=t
    if b in (0,9.0): return a,b,b
    for _ in range(2):
        g=False
        for x in dict.fromkeys(re.findall(r'\b(?:fn|stub)_([0-9a-f]{8})\(',best)):
            if x==a: continue
            for r in INT[:6]:
                v=rets(best,x,r)
                if not v: continue
                z=sc(v)
                if z<b-1e-6: b=z; best=v; g=True
                if z==0: break
            if b==0: break
        if not g or b==0: break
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
