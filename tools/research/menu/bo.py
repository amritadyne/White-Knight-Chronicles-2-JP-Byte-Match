"""bo.py MAXSCORE [ADDR...]: byte members as bool (u8 aliases everything, bool does not), and members that are only cleared as u32/float/pointer.
Each member alone, then greedily more. N= workers, LO= lower score bound."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
MB=re.compile(r'(?<=[;{] )(u8|FLT|bool|char|s8) ([a-z_]\w*(?:\[\w+\])?(?:, [a-z_]\w*(?:\[\w+\])?)*);')
MW=re.compile(r'(?<=[;{] )(u32|int|float|s32) ([a-z_]\w*(?:, [a-z_]\w*)*);')
def spl(t,m,f,E):
    L=m[2].split(', '); j=L.index(f); T=m[1]; D=''
    if L[:j]: D+=T+' '+', '.join(L[:j])+'; '
    D+=E+' '+f+'; '
    if L[j+1:]: D+=T+' '+', '.join(L[j+1:])+'; '
    return t[:m.start()]+D.strip()+t[m.end():]
def ins(t,i0):
    for m in list(MB.finditer(t,i0))+list(MW.finditer(t,i0)):
        pre=t[max(0,m.start()-3000):m.start()]
        s=max(pre.rfind('struct '),pre.rfind('class '),pre.rfind('union '))
        if s<0 or pre[s:].count('{')<=pre[s:].count('}'): continue
        yield m
def var(t):
    out=[]; i0=t.find('#include "wkc2.h"')
    if 'typedef u8 FLT;' in t: out.append(t.replace('typedef u8 FLT;','typedef bool FLT;'))
    M=list(ins(t,i0)); x=t; n=0
    for m in reversed(M):
        if m[1] in ('u8','FLT') and not re.search(r'\[',m[2]): x=x[:m.start()]+'bool '+m[2]+';'+x[m.end():]; n+=1
    if n>1: out.append(x)
    for m in M:
        for f in m[2].split(', '):
            nm=f.split('[')[0]
            if len(re.findall(r'\b%s\b'%nm,t[i0:]))<2: continue
            if m[1] in ('u8','FLT','char','s8'): out.append(spl(t,m,f,'bool'))
            elif m[1]=='bool': out.append(spl(t,m,f,'u8'))
            else:
                # members that are only ever cleared can have any type
                U=re.findall(r'(?:->|\.)%s\b(.{0,8})'%nm,t[i0:])
                if U and all(re.match(r' = 0(?:\.0f)?;',u) for u in U):
                    for E in ('u32','float','void*'):
                        if E!=m[1]: out.append(spl(t,m,f,E))
    return out[:44]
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
