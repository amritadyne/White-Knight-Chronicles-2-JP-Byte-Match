"""defg.py OUTDIR FILE...: globals defined in the file instead of declared extern.

GCC 4.1 keeps the address of an object defined in the same file in one register
(lwz r9,TOC; lwz r0,0(r9); ... mr r11,r9; members at offsets from one TOC slot),
where an extern one is loaded again and extended (clrldi). Tries every global,
then each alone, then all pairs' complement; arrays without a size get [64].
"""
import sys,os,re,multiprocessing as mp
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),'tools','tools/research','tools/research/menu']
import vary
def decls(s):
    """(start, end, name, definition) of simple extern object declarations"""
    r=[]
    for m in re.finditer(r'(extern "C" )?\bextern ("C" )?(?=[^;{}()]*?\bg_(?:@A|[0-9a-f]{8})_\d+)([^;(){}]*);',s):
        d=m.group(3)
        if ',' in d: continue
        n=re.search(r'g_(?:@A|[0-9a-f]{8})_\d+',d).group(0)
        d=re.sub(r'\bconst\b ?','',d) if not '*' in d else d
        d=d.replace('[]','[64]',1)
        c='extern "C" ' if (m.group(1) or m.group(2)) else ''
        r.append((m.start(),m.end(),n,'extern "C" { %s; }'%d))
    # a struct defined in the declaration itself: extern struct X { ... } g[...];
    for m in re.finditer(r'\bextern (struct (?:\w+ )?\{)',s):
        k=m.end()-1; d=0; i=k
        while i<len(s):
            d+=(s[i]=='{')-(s[i]=='}'); i+=1
            if d==0: break
        e=s.find(';',i)
        n=re.search(r'g_(?:@A|[0-9a-f]{8})_\d+',s[i:e])
        if n: r.append((m.start(),e+1,n.group(0),'extern "C" { '+s[m.start()+7:i]+s[i:e].replace('[]','[64]',1)+'; }'))
    return sorted(r)
def app(s,D):
    for a,b,n,d in sorted(D,reverse=True): s=s[:a]+d+s[b:]
    return s
def one(a):
    out,f=a
    try:
        s=vary.resolve(open(f).read()); z0=z=vary.score(s)[0]; b=None
        D=decls(s)
        if not D: return
        fl=re.search(r'// flags: (.*)',s).group(1)
        C=[D]+[[d] for d in D if len(D)>1]+([[d for d in D if d is not x] for x in D] if len(D)>2 else [])
        for c in C[:24]:
            t=app(s,c); T=[t]
            for g in {d[2] for d in c}:
                u=re.sub(r'(=\s*|\?\s*|:\s*)%s(\s*[;,:)+])'%g,r'\1&%s[0]\2'%g,t)
                if u!=t and g+'[' in t: T.append(u)
                u=re.sub(r'(=\s*)&%s\[0\](\s*[;,:)+])'%g,r'\1%s\2'%g,t)
                if u!=t: T.append(u)
            for t in T:
                for F in dict.fromkeys([fl,'-O2']):
                    u=re.sub(r'// flags: .*','// flags: '+F,t); v=vary.score(u)[0]
                    if v<z-1e-9: z,b=v,u
            if z==0: break
        ad=os.path.basename(f)[:8]
        if b: open('build/try/ti/done/%s.cpp'%ad if z==0 else '%s/%s.cpp'%(out,ad),'w').write(b)
        return ad,z0,z
    except Exception as e: return f,repr(e)[:90]
if __name__=='__main__':
    with mp.Pool(int(os.environ.get('J','4'))) as p:
        for r in p.imap_unordered(one,[(sys.argv[1],f) for f in sys.argv[2:]]):
            if r: print(*r,'EXACT' if r[-1]==0 else ('*' if len(r)==3 and r[2]<r[1] else ''),flush=True)
