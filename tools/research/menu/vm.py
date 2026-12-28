"""vm.py OUTDIR LIST: vi, vj and vk together: greedy over how callees are declared (result type, pure, throw(), renamed
builtin; plain callees, same-file stubs, virtual and __asm__ methods). J, LIM, MX as vi.py."""
import sys,re,os,time; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary,vi,vj,vk
from multiprocessing import Pool
P=' __attribute__((pure))'
ST=re.compile(r'static (?!void)[\w ]+?\**\s*__attribute__\(\(noinline\)\) (stub_[0-9a-f]{8})\(')
VM=re.compile(r'(?:virtual )(?!void\b)(?:[\w]+\s*\**)\s*(\w+)\((?:[^(){};]|\([^()]*\))*\)( const)?;')
AM=re.compile(r'(?<=[;{}\s])(?!return|else|new)(?:const )?(?!void )\w+\s*\**\s*(\w+)\((?:[^(){};]|\([^()]*\))*\)(?: const)?( __asm__\("fn_[0-9a-f]{8}"\));')
PU=re.compile(r' __attribute__\(\(pure\)\)')
def alts(s):
    for m in vi.V.finditer(s):
        for n in {'void':['int'],'int':['void'],'u32':['void']}[m[1]]: yield s[:m.start()]+n+s[m.end():]
    for i,j,x in list(vj.sites(s)): yield s[:i]+x+s[j:]
    for t in vk.alts(s): yield t
    for m in ST.finditer(s):
        if 'pure' not in m[0]: yield s[:m.start()]+m[0].replace('((noinline))','((noinline, pure))')+s[m.end():]
        yield s
    for m in VM.finditer(s):
        if re.search(r'(->|\.)%s\('%m[1],s): yield s[:m.end()-1]+P+';'+s[m.end():]
    for m in AM.finditer(s): yield s[:m.end()-1]+P+';'+s[m.end():]
    for m in PU.finditer(s): yield s[:m.start()]+s[m.end():]
def allpure(s):
    o=[]; k=0
    for m in vk.DEC.finditer(s):
        if re.match(r'void$',m[1].strip()) or m[1].split()[0] in ('return','else','new','delete') or m[2]+'(' not in s[m.end():]: continue
        o.append(s[k:m.end()-1]+P+';'); k=m.end()
    return ''.join(o)+s[k:]
def w(f):
    try:
        a=os.path.basename(f)[:8]; d='build/try/ti/done/%s.cpp'%a
        if os.path.exists(d): return
        s=vary.resolve(open(f).read()); z0=z=vary.score(s)[0]
        if z==0 or z>float(os.environ.get('MX','0.45')): return
        t0=time.time(); LIM=float(os.environ.get('LIM','60')); seen={s}
        def tr(t):
            if t in seen: return 9
            seen.add(t); return vary.score(t)[0]
        for t in (allpure(s),):
            y=tr(t)
            if y<z-1e-9: z,s=y,t
        go=True
        while go and z>0 and time.time()-t0<LIM:
            go=False
            for t in alts(s):
                y=tr(t)
                if y<z-1e-9: z,s,go=y,t,True; break
                if time.time()-t0>LIM: break
        if z<z0:
            open(d if z==0 else sys.argv[1]+'/%s.cpp'%a,'w').write(s)
            return a,round(z0,3),round(z,3),'EXACT' if z==0 else ''
    except Exception as e: return f,repr(e)[:80]
if __name__=='__main__':
    F=[l.split()[-1] for l in open(sys.argv[2]) if l.strip()]
    with Pool(int(os.environ.get('J','3'))) as p:
        for r in p.imap_unordered(w,F,1):
            if r: print(*r,flush=True)
