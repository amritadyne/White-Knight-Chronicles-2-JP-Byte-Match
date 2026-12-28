"""en2.py MAXSCORE [ADDR...]: as en.py for the other places an own alias set can hide: extern int/u32 globals, `*(int*)(...)` reads and writes,
int/u32 arrays in structs, and 1 and 2 byte members (packed enums). N= workers, LO= lower score bound."""
import sys,re,os
src=open('/home/user/White-Knight-Chronicles-2-JP-Byte-Match/build/heron/en.py').read().split("def var(t)")[0]; exec(src)
RNG={'int':('-2147483647 - 1','0x7fffffff',''),'u32':('0','0xffffffffu',''),'u16':('0','0xffff',' __attribute__((packed))'),'s16':('-32768','32767',' __attribute__((packed))'),'short':('-32768','32767',' __attribute__((packed))'),'u8':('0','255',' __attribute__((packed))'),'s8':('-128','127',' __attribute__((packed))'),'bool':('0','255',' __attribute__((packed))')}
def wr(x,f,E):
    x=re.sub(r'((?:->|\.)%s(?:\[[^\]]*\])? = )((?:[^;{}()]|\([^;{}()]*(?:\([^;{}()]*\)[^;{}()]*)*\))+);'%f,lambda q:q[1]+'(%s)(%s);'%(E,q[2]),x)
    return re.sub(r'(?<=[;{}] )(%s(?:\[[^\]]*\])? = )([^;{}]+);'%f,lambda q:q[1]+'(%s)(%s);'%(E,q[2]),x)
def var(t):
    out=[]; k=t.count('enum ZE'); i0=t.find('#include "wkc2.h"')+17
    def add(a,b,new,T,fix):
        E='ZE%d_'%k; lo,hi,at=RNG[T]; en='\nenum %s { %s_a = %s, %s_b = %s }%s;\n'%(E,E,lo,E,hi,at)
        x=t[:a]+new.replace('ZZ',E)+t[b:]; x=x[:i0]+en+x[i0:]; out.append(fix(x,E))
    for m in re.finditer(r'(?<=[;{] )(int|u32|u16|s16|short|u8|s8|bool) ([a-z_]\w*(?:\[\w+\])?(?:, [a-z_]\w*(?:\[\w+\])?)*);',t[i0:]):
        a=i0+m.start(); b=i0+m.end(); pre=t[max(0,a-3000):a]; s=max(pre.rfind('struct '),pre.rfind('class '),pre.rfind('union '))
        if s<0 or pre[s:].count('{')<=pre[s:].count('}'): continue
        L=m[2].split(', '); T=m[1]
        for j,f in enumerate(L):
            n=f.split('[')[0]
            if T in ('int','u32') and '[' not in f: continue
            if not re.search(r'(?:->|\.|\W)%s\b'%n,t[b:]): continue
            D=(T+' '+', '.join(L[:j])+'; ' if L[:j] else '')+'ZZ '+f+';'+(' '+T+' '+', '.join(L[j+1:])+';' if L[j+1:] else '')
            add(a,b,D,T,lambda x,E,n=n:wr(x,n,E))
    for m in re.finditer(r'extern (int|u32|u16|u8|bool) (g_[\w@]+)(\[\w*\])?;',t):
        n=m[2]; add(m.start(),m.end(),'extern ZZ %s%s;'%(n,m[3] or ''),m[1],lambda x,E,n=n:re.sub(r'(?<![\w>.])(%s(?:\[[^\]]*\])? = )([^;{}]+);'%re.escape(n),lambda q:q[1]+'(%s)(%s);'%(E,q[2]),x))
    seen=set()
    for m in re.finditer(r'\*\((int|u32)\*\)(\((?:[^()]|\([^()]*\))*\))( = )?',t[i0:]):
        c=m[0]
        if c in seen: continue
        seen.add(c); T=m[1]
        def fix(x,E,m=m,T=T):
            s='*(%s*)%s'%(T,m[2]); d='*(%s*)%s'%(E,m[2])
            x=re.sub(re.escape(s)+r' = ([^;{}]+);',lambda q:d+' = (%s)(%s);'%(E,q[1]),x); return x.replace(s,d)
        add(i0,i0,'',T,fix)
    return out[:60]
def one(J):
    a,p=J; t=open(p).read(); b=b0=sc(t); best=t
    if b in (0,9.0): return a,b,b
    for r in range(3):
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
