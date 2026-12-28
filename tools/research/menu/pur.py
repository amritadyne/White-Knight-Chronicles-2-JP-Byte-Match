"""pur.py OUTDIR LIST: near misses that need a callee declared pure, or a loop bound that
is converted inside the loop (`u16 n` / `n = s->n` read in the condition).
strcmp, strlen, memcmp are pure builtins in the original: the loop bound is then
hoisted by the loop optimizer and `cmpw i,n` has its operands in that order."""
import sys,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary
from multiprocessing import Pool
P='00bc36d0 00bc2fc0 00bc2fd0 00bc2f00 00bc8710 00bc37b0'.split()
def w(f):
    try:
        s=vary.resolve(open(f).read()); z0=vary.score(s)[0]; a=os.path.basename(f)[:8]
        if z0==0 or z0>float(os.environ.get('MX','0.6')) or os.path.exists('build/try/ti/done/%s.cpp'%a): return
        best=(z0,s); C=[s]
        def pure(t,names):
            for n in names:
                t=re.sub(r'(fn_%s\([^;{}]*?\))\s*;'%n,lambda m:m.group(1)+' __attribute__((pure));',t,count=1) if re.search(r'(extern "C" |[{;] *)[\w\*]+[ \*]+fn_%s\('%n,t) else t
            return t
        us=[n for n in P if 'fn_'+n in s]
        if us:
            C.append(pure(s,us))
            if len(us)>1: C+=[pure(s,[n]) for n in us]
        D=[]
        i=max(m.start() for m in re.finditer(r'fn_@A\(',s))
        for base in C:
            i=max(m.start() for m in re.finditer(r'fn_@A\(',base)); h,b=base[:i],base[i:]
            D.append(base)
            # int n = x->n;  used only in loop conditions -> inline the expression, or narrow the type
            for m in re.finditer(r'\b(?:const )?(int|u32|s32|short|u16|u8|s8|unsigned) (\w+) = ((?:\(\w+\))?)([^;{}]{1,60});',b):
                v,e=m.group(2),m.group(4); rest=b[m.end():]
                if not re.search(r'(for|while) \([^{]*[<>=] ?%s\b'%v,rest) : continue
                for ty in ('u16','u8','short','int','u32'):
                    if ty!=m.group(1): D.append(h+b[:m.start()]+'%s %s = %s;'%(ty,v,e)+rest)
                if '(' not in e and not re.search(r'\b%s\b\s*(=[^=]|\+\+|--)'%v,rest):
                    D.append(h+b[:m.start()]+re.sub(r'\b%s\b'%v,'(%s)'%e,rest))
        for t in D[1:]:
            z=vary.score(t)[0]
            if z<best[0]-1e-9: best=(z,t)
            if z==0: break
        z,s=best
        if z<z0:
            open('build/try/ti/done/%s.cpp'%a if z==0 else sys.argv[1]+'/%s.cpp'%a,'w').write(s)
            return a,round(z0,3),round(z,3),'EXACT' if z==0 else ''
    except Exception as e: return f,repr(e)[:80]
if __name__=='__main__':
    F=[l.split()[-1] for l in open(sys.argv[2]) if l.strip()]
    with Pool(int(os.environ.get('J','3'))) as p:
        for r in p.imap_unordered(w,F,2):
            if r: print(*r,flush=True)
