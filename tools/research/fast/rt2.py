"""rt.py FILES: toggle the declared return types of the callees; keeps improvements, writes matches to $S/rtok/ADDR.cpp"""
import bat,sys,re,os,itertools,random
S=os.environ['S']; os.makedirs(S+'/rtok',exist_ok=True)
def used(body,n):
    u=[]
    for m in re.finditer(r'\b%s\('%n,body):
        p=body[:m.start()].rstrip()
        # strip a (void) or nothing
        if p.endswith(('(void)',)): u.append(False); continue
        if p=='' or p[-1] in ';{}:' or p.endswith('else') : u.append(False); continue
        if p[-1]==')':
            d=0
            for i in range(len(p)-1,-1,-1):
                d+=(p[i]==')')-(p[i]=='(')
                if d==0: break
            u.append(not re.search(r'\b(if|for|while)\s*$',p[:i])); continue
        u.append(True)
    return u
PR=re.compile(r'(?P<ty>(?:const )?[A-Za-z_]\w*(?: long long| long)?(?: ?\*+)?) ?(?P<n>fn_[0-9a-f]{8})\((?P<a>[^;{}]*?)\);')
ST=re.compile(r'(?m)^static (?P<ty>(?:const )?[A-Za-z_][\w ]*?\**) ?__attribute__\(\((?:__)?noinline(?:__)?\)\) (?P<n>\w+)\((?P<a>[^{}]*)\) \{[^{}]*\}')
def variants(src,cap=300):
    ds=[]
    for rx,k in ((PR,'p'),(ST,'s')):
        for m in rx.finditer(src):
            ty=m['ty'].strip(); n=m['n']
            if ty in('return','else','extern','typedef'): continue
            rest=src[m.end():]; u=used(rest,n)
            if not u: continue
            ptr=ty.endswith('*'); fl=ty in('float','double','V4','vec_float4') or (not ptr and ty not in('void','int','u32','bool','s32','u8','u16','s16','s64','u64','char','long long','unsigned long long'))
            if fl: continue
            if not any(u): op=[(t,'') for t in ('void','int','void*','u64') if t!=ty]
            elif ptr: op=[('int','(%s)'%ty),('u32','(%s)'%ty)]
            else: op=[(t,'') for t in ('int','u32','bool') if t!=ty]+[('void*','(%s)'%('int' if ty=='bool' else ty))]
            ds.append((n,k,m['a'],ty,op))
    def app(ch):
        s=src
        for (n,k,a,ty,_),c in ch:
            t,cast=c
            if k=='p': s=re.sub(r'(?:const )?[A-Za-z_]\w*(?: long long| long)?(?: ?\*+)? ?%s\((?=[^;{}]*?\);)'%n,lambda m:(t+' '+n+'(') if PR.match(s,m.start()) else m[0],s,count=1)
            else: s=re.sub(r'(?m)^static [^\n{}]*?\b%s\([^{}]*\) \{[^{}]*\}'%n,lambda m:'static %s __attribute__((noinline)) %s(%s) { %s }'%(t,n,a,'__asm__ volatile ("" : : : "memory");' if t=='void' else '%s r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r;'%t),s,count=1)
            if cast:
                i=re.search(r'\b%s\([^{};]*\)(?:;| \{[^{}]*\})'%n,s).end()
                s=s[:i]+re.sub(r'(?<![\w.])%s\('%n,cast+n+'(',s[i:])
        return s
    out=[]
    one=[[(d,c)] for d in ds for c in d[4]]
    out+=one
    two=[[(d,c),(e,f)] for d,e in itertools.combinations(ds,2) for c in d[4] for f in e[4]]
    random.Random(1).shuffle(two); out+=two[:cap//2]
    for _ in range(cap//2):
        c=[(d,random.choice(d[4])) for d in ds if random.random()<.5]
        if c: out.append(c)
    r=[];seen={src}
    for c in out:
        try: s=app(c)
        except Exception: continue
        if s not in seen: seen.add(s); r.append(s)
    return r
import glob
DONE=set(l.strip() for l in open(S+'/m_land14.txt'))|{x[-12:-4] for d in('gm','rtok') for x in glob.glob(S+'/%s/*.cpp'%d) if 'near' not in x}
def go(f):
    src=open(f).read(); a=re.search(r'([0-9a-f]{8})(?=\.cpp)',f)[1]
    fl=os.environ.get('FLX')
    fl=fl.split() if fl else (['-O3','-fno-strict-aliasing','-fno-exceptions'] if '00c80000'<=a<'01000000' else ['-O2'])
    if a in DONE: return a,0,0
    b=bat.score(a,[src],fl=fl)[0][0]
    if b in(0,999) or b>int(os.environ.get('MX','60')): return a,b,b
    v=variants(src)
    if not v: return a,b,b
    s,_=bat.score(a,v,fl=fl,w=1); m=min(s)
    if m<b:
        w=v[s.index(m)]; open((S+'/rtok/%s.cpp' if m==0 else S+'/rtok/near_%s.cpp')%a,'w').write(w)
    return a,b,m
if __name__=='__main__':
    from multiprocessing import Pool
    fs=sys.argv[1:]
    with Pool(4) as p:
        for a,b,m in p.imap_unordered(go,fs):
            if m<b: print(a,b,'->',m,flush=True)
