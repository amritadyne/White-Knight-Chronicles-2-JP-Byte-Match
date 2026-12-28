"""vi.py OUTDIR LIST: near misses where a callee returns something else than declared.
Tries `void fn_X(` as int, all callees at once and one at a time (greedy), and unused `int`/`u32` ones as void."""
import sys,re,os,time; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary
from multiprocessing import Pool
V=re.compile(r'(?<![\w>.])(void|int|u32)(?= ((?:fn_|stub_)[0-9a-f]{8})\([^{};]*\)(?: throw\(\)| const)?;)')
def w(f):
    try:
        a=os.path.basename(f)[:8]
        if os.path.exists('build/try/ti/done/%s.cpp'%a): return
        s=vary.resolve(open(f).read()); z0=z=vary.score(s)[0]
        if z==0 or z>float(os.environ.get('MX','0.45')): return
        t0=time.time(); LIM=float(os.environ.get('LIM','40'))
        for fr,to in (('void','int'),('int','void'),('u32','void')):
            t=V.sub(lambda m: to if m[1]==fr else m[1],s); y=vary.score(t)[0] if t!=s else 9
            if y<z-1e-9: z,s=y,t
        go=True
        while go and z>0 and time.time()-t0<LIM:
            go=False
            for m in list(V.finditer(s)):
                for n in ({'void':['int'],'int':['void'],'u32':['void']}[m[1]]):
                    t=s[:m.start()]+n+s[m.end():]; y=vary.score(t)[0]
                    if y<z-1e-9: z,s,go=y,t,True; break
                if go or time.time()-t0>LIM: break
        if z<z0:
            open('build/try/ti/done/%s.cpp'%a if z==0 else sys.argv[1]+'/%s.cpp'%a,'w').write(s)
            return a,round(z0,3),round(z,3),'EXACT' if z==0 else ''
    except Exception as e: return f,repr(e)[:80]
if __name__=='__main__':
    F=[l.split()[-1] for l in open(sys.argv[2]) if l.strip()]
    with Pool(int(os.environ.get('J','3'))) as p:
        for r in p.imap_unordered(w,F,1):
            if r: print(*r,flush=True)
