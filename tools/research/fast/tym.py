# member/param/local type mutator: tym.py FILES  (env FL); uses -fpermissive to find, prints results
import bat,os,re,sys
S=os.environ['S']; FL=os.environ.get('FL','-O2').split()
ALT=['u32','int','void*','char*','const char*','u16*','long','float*']
def muts(s):
    out=[]; end=s.index('// as')
    # split declarations "T a, b, c;" inside structs
    for m in re.finditer(r'(?<=[{;(,] )(unsigned int|u32|int|s32|void\*|char\*|const char\*|const void\*|[A-Z]\w*\*) (?=\w+\s*(?:[;,)\[]))',s[:end]):
        for t in ALT:
            if t!=m[1]: out.append((s[:m.start()]+t+' '+s[m.end():],(m.start(),m[1],t,s[m.end():m.end()+12])))
    # lists: isolate each name
    for m in re.finditer(r'(?<=[{;] )(u32|int|s32|void\*|char\*) (\w+(?:, \w+)+);',s[:end]):
        ns=m[2].split(', ')
        for i,n in enumerate(ns):
            for t in ('void*','char*','int','u32'):
                if t==m[1]: continue
                parts=[]
                if ns[:i]: parts.append('%s %s;'%(m[1],', '.join(ns[:i])))
                parts.append('%s %s;'%(t,n))
                if ns[i+1:]: parts.append('%s %s;'%(m[1],', '.join(ns[i+1:])))
                if '*' in m[1]: continue
                out.append((s[:m.start()]+' '.join(parts)+s[m.end():],(m.start(),m[1],t,n)))
    return out
def run(p,rounds=3):
    s=open(p).read(); a=re.search(r'// as \S+ ([0-9a-f]{8})',s)[1]; fl=FL+['-fpermissive']
    b=bat.score(a,[s],fl=fl)[0][0]; b0=b; log=[]
    for _ in range(rounds):
        M=muts(s)
        if not M: break
        r,_d=bat.score(a,[x[0] for x in M],fl=fl); k=min(range(len(r)),key=lambda k:r[k])
        if r[k]>=b: break
        b=r[k]; s=M[k][0]; log.append(M[k][1])
        if b==0: break
    print(a,b0,'->',b,log,flush=True)
    if b<b0:
        st=bat.score(a,[s],fl=FL)[0][0]; open(S+'/tym/%s%s.cpp'%('' if st==0 else 'p%d_'%b,a),'w').write(s)
if __name__=='__main__':
    os.makedirs(S+'/tym',exist_ok=True)
    for p in sys.argv[1:]:
        try: run(p)
        except Exception as e: print(p[-12:],repr(e)[:80])
