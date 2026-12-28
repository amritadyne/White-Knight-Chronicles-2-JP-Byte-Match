"""vn.py OUTDIR LIST: greedy over how data is declared: globals const, volatile or defined here instead of extern;
pointer parameters and members __restrict__, const or volatile. J, LIM, MX as vi.py."""
import sys,re,os,time; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary
from multiprocessing import Pool
G=re.compile(r'extern (?!"C")((?:const |volatile )?[\w]+(?: [\w]+)?\s*\**)\s*(g_\w+)((?:\[\w*\])*)\s*;')
PA=re.compile(r'((?:[\w]+)\s*\*+)\s*(\w+)(?=[,)])')
ME=re.compile(r'(?<=[;{] )((?:struct )?\w+\s*\*+)\s*(\w+);')
def alts(s):
    for m in list(G.finditer(s)):
        t,n,a=m[1],m[2],m[3]
        if len(re.findall(r'\b%s\b'%n,s))<2: continue
        if 'const' not in t: yield s[:m.start()]+'extern %s const %s%s;'%(t,n,a)+s[m.end():]
        if 'volatile' not in t: yield s[:m.start()]+'extern %s volatile %s%s;'%(t,n,a)+s[m.end():]
        yield s[:m.start()]+'extern %s %s%s __attribute__((visibility("hidden")));'%(t,n,a)+s[m.end():]
        if a=='[]': yield s[:m.start()]+'extern %s %s[] ;'%(t,n)+s[m.end():]
    i=s.rfind('_@A('); 
    if i<0: i=s.find('@A(')
    if i>0:
        e=s.find('{',i)
        for m in list(PA.finditer(s,i,e)): yield s[:m.start()]+m[1]+' __restrict__ '+m[2]+s[m.end():]
    for m in list(ME.finditer(s)):
        if not re.search(r'(->|\.)%s\b'%m[2],s): continue
        yield s[:m.start()]+m[1]+' volatile '+m[2]+';'+s[m.end():]
        yield s[:m.start()]+m[1]+' __restrict__ '+m[2]+';'+s[m.end():]
def w(f):
    try:
        a=os.path.basename(f)[:8]; d='build/try/ti/done/%s.cpp'%a
        if os.path.exists(d): return
        s=vary.resolve(open(f).read()); z0=z=vary.score(s)[0]
        if z==0 or z>float(os.environ.get('MX','0.45')): return
        t0=time.time(); LIM=float(os.environ.get('LIM','60')); seen={s}; go=True
        while go and z>0 and time.time()-t0<LIM:
            go=False
            for t in alts(s):
                if t in seen: continue
                seen.add(t); y=vary.score(t)[0]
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
