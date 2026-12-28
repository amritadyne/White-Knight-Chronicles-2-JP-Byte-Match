"""vj.py OUTDIR LIST: as vi.py, for same-file stubs, virtual methods, methods bound with __asm__ and function pointers."""
import sys,re,os,time; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary
from multiprocessing import Pool
R=[ (re.compile(r'static void (__attribute__\(\(noinline\)\) stub_[0-9a-f]{8}\([^{};]*\)) \{ __asm__ volatile \("" : : ([^;{}]*)\); \}'), r'static u32 \1 { u32 r; __asm__ volatile ("" : "=r"(r) : \2); return r; }'),
    (re.compile(r'static (?:u32|int) (__attribute__\(\(noinline\)\) stub_[0-9a-f]{8}\([^{};]*\)) \{ (?:u32|int) r; __asm__ volatile \("" : "=r"\(r\) : ([^;{}]*)\); return r; \}'), r'static void \1 { __asm__ volatile ("" : : \2); }'),
    (re.compile(r'virtual void (\w+\([^{};]*\)(?: const)?(?: = 0)?;)'), r'virtual int \1'),
    (re.compile(r'virtual (?:int|u32) (\w+\([^{};]*\)(?: const)?(?: = 0)?;)'), r'virtual void \1'),
    (re.compile(r'(?<![\w>.~])void (\w+\([^{};]*\)(?: const)?(?: throw\(\))? __asm__\()'), r'int \1'),
    (re.compile(r'(?<![\w>.~])void (\(\*\w*\)\()'), r'int \1') ]
def sites(s):
    b=s[s.find('//BODY'):]; u=set()
    for i,(r,t) in enumerate(R):
        for m in r.finditer(s):
            if i in (2,3):
                n=re.match(r'virtual \w+ (\w+)',m[0])[1]
                if not re.search(r'(->|\.)%s\('%n,s): continue
            yield m.start(),m.end(),m.expand(t)
def w(f):
    try:
        a=os.path.basename(f)[:8]
        if os.path.exists('build/try/ti/done/%s.cpp'%a): return
        s=vary.resolve(open(f).read())
        if not next(sites(s),None): return
        z0=z=vary.score(s)[0]
        if z==0 or z>float(os.environ.get('MX','0.45')): return
        t0=time.time(); LIM=float(os.environ.get('LIM','40'))
        t=s
        for i,j,x in reversed(sorted(sites(s))): t=t[:i]+x+t[j:]
        y=vary.score(t)[0]
        if y<z-1e-9: z,s=y,t
        go=True
        while go and z>0 and time.time()-t0<LIM:
            go=False
            for i,j,x in list(sites(s)):
                t=s[:i]+x+s[j:]; y=vary.score(t)[0]
                if y<z-1e-9: z,s,go=y,t,True; break
                if time.time()-t0>LIM: break
        if z<z0:
            open('build/try/ti/done/%s.cpp'%a if z==0 else sys.argv[1]+'/%s.cpp'%a,'w').write(s)
            return a,round(z0,3),round(z,3),'EXACT' if z==0 else ''
    except Exception as e: return f,repr(e)[:80]
if __name__=='__main__':
    F=[l.split()[-1] for l in open(sys.argv[2]) if l.strip()]
    with Pool(int(os.environ.get('J','3'))) as p:
        for r in p.imap_unordered(w,F,1):
            if r: print(*r,flush=True)
