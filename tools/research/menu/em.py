"""em.py MAXSCORE [ADDR...]: one-byte members as bool or packed one-byte enums (own alias set: a u8 load has alias set 0 and
cannot move past any store, not even the saves of the prologue). Each u8/s8/char member alone, all as bool, then greedily more. N= workers, LO= lower score bound."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
def sc(t):
    try: return vary.score(t)[0]
    except Exception: return 9.0
MB=re.compile(r'(?<=[;{] )(u8|s8|char) ([a-z_]\w*(?:, [a-z_]\w*)*);')
def var(t):
    out=[]; k=t.count('enum ZE'); i1=t.find('#include "wkc2.h"')
    al=MB.sub(lambda m:m[0] if m[1]=='s8' else 'bool '+m[2]+';',t[i1:])
    if al!=t[i1:]: out.append(t[:i1]+al)
    for m in MB.finditer(t,i1):
        L=m[2].split(', ')
        for f in L:
            o=[g for g in L if g!=f]
            if len(L)==1: out.append(t[:m.start()]+'bool '+f+';'+t[m.end():])
            else:
                j=L.index(f); D=(m[1]+' '+', '.join(L[:j])+'; ' if j else '')+'bool '+f+';'+(' '+m[1]+' '+', '.join(L[j+1:])+';' if L[j+1:] else '')
                out.append(t[:m.start()]+D+t[m.end():])
    i0=t.find('#include "wkc2.h"')
    for m in MB.finditer(t,i0):
        # only inside struct bodies: the text before has an open struct
        pre=t[max(0,m.start()-3000):m.start()]
        s=max(pre.rfind('struct '),pre.rfind('class '),pre.rfind('union '))
        if s<0 or pre[s:].count('{')<=pre[s:].count('}'): continue
        L=m[2].split(', ')
        for f in L:
            # split the declaration round f
            j=L.index(f); T=m[1]; E='ZE%d_'%k; D=''
            if L[:j]: D+=T+' '+', '.join(L[:j])+'; '
            D+=E+' '+f+'; '
            if L[j+1:]: D+=T+' '+', '.join(L[j+1:])+'; '
            x=t[:m.start()]+D.strip()+t[m.end():]
            en='enum %s { %s_a = %s, %s_b = %s } __attribute__((packed));\n'%(E,E,'-128' if T=='s8' else '0',E,'127' if T=='s8' else '255')
            p=x.index('#include "wkc2.h"')+len('#include "wkc2.h"'); x=x[:p]+'\n'+en+x[p:]
            if not re.search(r'(?:->|\.|\W)%s\b'%f,x[p+len(en)+m.end()-i0:]): continue
            x=re.sub(r'((?:->|\.)%s = )((?:[^;{}()]|\([^;{}()]*(?:\([^;{}()]*\)[^;{}()]*)*\))+);'%f,lambda q:q[1]+'(%s)(%s);'%(E,q[2]),x)
            x=re.sub(r'(?<=[;{}] )(%s = )([^;{}]+);'%f,lambda q:q[1]+'(%s)(%s);'%(E,q[2]),x)
            out.append(x)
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
