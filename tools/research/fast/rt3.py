"""rt3.py FILES: toggle definition of struct globals, stub<->extern callee and memset names, combined with rt2's return types"""
import rt2,bat,re,os,sys,random,itertools
from rt2 import S,ST,PR,DONE
EX=re.compile(r'(extern "C" \{ )?extern (?P<t>(?:const )?(?!int\b|u32\b|void\b|char\b|float\b|double\b)[A-Za-z_]\w*) (?P<n>g_[0-9a-f]{8}_)(?P<arr>\[\d*\])?;( \})?')
DF=re.compile(r'(?m)(?:(?<=[;}\n] )|(?<=[;}\n])|^)(?P<t>(?!return|extern|struct|union|else|static|const|typedef)[A-Z]\w*) (?P<n>g_[0-9a-f]{8}_);')
def tog(src):
    T=[]
    for m in EX.finditer(src):
        o=m[0]; t,n,a=m['t'],m['n'],m['arr'] or ''
        T.append([(o,x) for x in ('%s %s%s = {1};'%(t,n,a if a!='[]' else '[1]'),'%s %s%s;'%(t,n,a if a!='[]' else '[1]'),'%s %s%s = {{1}};'%(t,n,a if a!='[]' else '[1]'))])
    for m in DF.finditer(src):
        o=m[0]; T.append([(o,x) for x in ('extern "C" { extern %s %s; }'%(m['t'],m['n']),'%s %s = {1};'%(m['t'],m['n']),'%s %s = {{1}};'%(m['t'],m['n']))])
    for m in ST.finditer(src):
        n=m['n']; x=re.match(r'stub_([0-9a-f]{8})$',n)
        if x: T.append([(m[0],'extern "C" %s fn_%s(%s);'%(m['ty'].strip(),x[1],m['a']),(n,'fn_'+x[1]))])
    return T
def app(s,ch):
    for c in ch:
        s=s.replace(c[0],c[1],1)
        if len(c)>2: s=re.sub(r'\b%s\b'%c[2][0],c[2][1],s)
    return s
def variants(src,cap=200):
    T=tog(src); 
    if not T: return []
    r=[]
    for k in (1,2):
        for cs in itertools.combinations(T,k):
            r+=[app(src,ch) for ch in itertools.product(*cs)]
    r=r[:60]
    base=list(r); random.Random(2).shuffle(base)
    for b in base[:12]: 
        v=rt2.variants(b,40); r+=v[:20]
    seen=set(); o=[]
    for x in r:
        if x not in seen and x!=src: seen.add(x); o.append(x)
    return o[:cap*2]
def go(f):
    src=open(f).read(); a=re.search(r'([0-9a-f]{8})(?=\.cpp)',f)[1]
    if a in DONE: return a,0,0
    m0=re.match(r'// flags (.*)',src)
    fl=os.environ.get('FLX'); fl=fl.split() if fl else m0[1].split() if m0 else (['-O3','-fno-strict-aliasing','-fno-exceptions'] if '00c80000'<=a<'01000000' else ['-O2'])
    b=bat.score(a,[src],fl=fl)[0][0]
    if b in(0,999) or b>int(os.environ.get('MX','60')): return a,b,b
    v=variants(src)
    if not v: return a,b,b
    s,_=bat.score(a,v,fl=fl,w=1); m=min(s)
    if m<b: open((S+'/rtok/%s.cpp' if m==0 else S+'/rtok/near_%s.cpp')%a,'w').write(v[s.index(m)])
    return a,b,m
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(int(os.environ.get('NP','4'))) as p:
        for a,b,m in p.imap_unordered(go,sys.argv[1:]):
            if m<b: print(a,b,'->',m,flush=True)
    print('done')
