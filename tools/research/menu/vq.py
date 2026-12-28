"""vq.py OUTDIR LIST: null tests on pointers declared as integers and the other way round (the branch layout differs), greedy.
A small wrapper class changes the declared type of a member, local or parameter without touching its uses. J, LIM, MX as vi.py."""
import sys,re,os,time; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary
from multiprocessing import Pool
W1='template<class T> struct IP { u32 v; operator T*() const { return (T*)v; } T* operator->() const { return (T*)v; } void operator=(T* p) { v = (u32)p; } T* operator++() { v += sizeof(T); return (T*)v; } T* operator++(int) { u32 o = v; v += sizeof(T); return (T*)o; } void operator+=(int n) { v += n * sizeof(T); } };\n'
W2='template<class T> struct IL { u32 v; IL() {} IL(T* p) : v((u32)p) {} operator T*() const { return (T*)v; } T* operator->() const { return (T*)v; } void operator=(T* p) { v = (u32)p; } T* operator++() { v += sizeof(T); return (T*)v; } T* operator++(int) { u32 o = v; v += sizeof(T); return (T*)o; } void operator+=(int n) { v += n * sizeof(T); } };\n'
W3='struct PI { void* p; operator u32() const { return (u32)p; } void operator=(u32 x) { p = (void*)x; } };\n'
W4='struct PL { void* p; PL() {} PL(u32 x) : p((void*)x) {} operator u32() const { return (u32)p; } void operator=(u32 x) { p = (void*)x; } };\n'
ME=re.compile(r'(?<=[;{] )((?:struct )?\w+\s*\**)\s*\*\s*(\w+);')
MI=re.compile(r'(?<=[;{] )(?:u32|int)\s+(\w+);')
LO=re.compile(r'(?<=[;{}(] )((?:const )?\w+\s*\**)\s*\*\s*(\w+)( = |;)')
LI=re.compile(r'(?<=[;{}(] )(?:u32|int)\s+(\w+)( = )')
def tested(s,n): return re.search(r'(!|\(|&& |\|\| )[\w>\-.\[\]()]*\b%s( && | \|\| |\)| \?| [!=]= 0)'%n,s)
def put(s,w):
    n=re.search(r'struct (\w\w) \{',w)[1]
    if re.search(r'struct %s \{'%n,s): return s
    i=s.index('#include "wkc2.h"'); i=s.index('\n',i)+1
    return s[:i]+w+s[i:]
def alts(s):
    b=s.rfind('fn_@A(')
    if b<0: b=len(s)
    for m in list(ME.finditer(s)):
        if m.start()<b and tested(s,m[2]) and 'return' not in m[1]: yield put(s[:m.start()]+'IP<%s> %s;'%(m[1].strip(),m[2])+s[m.end():],W1)
    for m in list(LO.finditer(s)):
        if tested(s,m[2]) and 'return' not in m[1] and '=' in m[3]: yield put(s[:m.start()]+'IL<%s> %s = '%(m[1].strip(),m[2])+s[m.end():],W2)
    for m in list(MI.finditer(s)):
        if m.start()<b and tested(s,m[1]): yield put(s[:m.start()]+'PI %s;'%m[1]+s[m.end():],W3)
    for m in list(LI.finditer(s)):
        if m.start()>b and tested(s,m[1]): yield put(s[:m.start()]+'PL %s = '%m[1]+s[m.end():],W4)
    if b<len(s):
        e=s.find(')',b); o=s.find('{',e)
        for m in list(re.finditer(r'((?:const )?\w+\s*\**)\s*\*\s*(\w+)(?=[,)])',s[:e+1][b:])):
            if not tested(s,m[2]): continue
            t=s[:b+m.start()]+'u32 %s_'%m[2]+s[b+m.end():o+1]+' IL<%s> %s((%s*)%s_);'%(m[1].strip(),m[2],m[1].strip(),m[2])+s[o+1:]
            yield put(t,W2)
def w(f):
    try:
        a=os.path.basename(f)[:8]; d='build/try/ti/done/%s.cpp'%a
        if os.path.exists(d): return
        s=vary.resolve(open(f).read()); z0=z=vary.score(s)[0]
        if z==0 or z>float(os.environ.get('MX','0.6')): return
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
