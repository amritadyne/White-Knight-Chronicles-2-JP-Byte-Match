# conv.py FILE|LO HI [MAX]: near-misses again with pointer types that keep register copies apart:
# a parameter taken as const/volatile/void*/u32 and converted, at entry or at each use; a struct
# member made volatile; an inline method made const over mutable members. Climbs while it gains.
import os,sys,re,glob,bat,itertools
S=os.environ['S']; MX=int(os.environ.get('MX','40'))
have=set(open(S+'/m_now.txt').read().split())|{g[-12:-4] for g in glob.glob(S+'/gm/*.cpp')}|{g[-12:-4] for g in glob.glob(S+'/held/*.cpp')}
FN=re.compile(r'(?:^|(?<=[;{}\n])\s*)((?:static |inline |__attribute__\(\([^)]*\)+ )*[\w:]+[\w \*&:]*?[\s\*&])(~?[\w:~]+)\(([^(){};]*)\)((?: const| volatile)*\s*(?::[^{};]*)?)\{')
MEM=re.compile(r'(?<=[;{])(\s*)((?:const |struct |unsigned )?\w+)((?:\s*\*)*)(\s+|(?<=\*)\s*)(\w+)(\s*;)')
KW={'return','else','goto','break','delete','case','typedef','using','extern','struct','union','class','new','continue','static'}
def body_end(s,i):
    d=0
    while i<len(s):
        if s[i]=='{': d+=1
        elif s[i]=='}':
            d-=1
            if d==0: return i
        i+=1
    return len(s)
def variants(s):
    out=[]
    for m in FN.finditer(s):
        if m[1].split()[0] in KW|{'if','while','for','switch'} or m[2] in('if','while','for','switch'): continue
        if 'noinline' in m[1]: continue
        ps=m[3].split(','); e=body_end(s,m.end()-1); body=s[m.end():e]
        for k,p in enumerate(ps):
            q=re.fullmatch(r'\s*((?:const |volatile |struct )*)(\w+)\s*([*&])\s*(\w+)\s*',p)
            if not q or q[2] in('char',) and 0: continue
            cv,T,am,n=q[1],q[2],q[3],q[4]; use='&' if am=='&' else ''
            def put(np,pre,b=None):
                a=ps[:]; a[k]=(' ' if k else '')+np
                out.append(s[:m.start(3)]+','.join(a)+s[m.end(3):m.end()]+pre+(body if b is None else b)+s[e:])
            base=cv.replace('volatile ','')
            for nt in ('const ','volatile '):
                if nt in cv: continue
                if am=='*':
                    put('%s%s* %s_c'%(nt,T,n),' %s%s* %s = (%s%s*)%s_c;'%(cv,T,n,cv,T,n))
                    put('%s%s* %s'%(nt,T,n),'',re.sub(r'(?<![\w.>])%s\b(?!\s*=[^=]|\+\+|--)'%n,'((%s%s*)%s)'%(cv,T,n),body))
                else: put('%s%s& %s_c'%(nt,T,n),' %s%s& %s = (%s%s&)%s_c;'%(cv,T,n,cv,T,n))
            if am=='*' and T!='void':
                put('void* %s_c'%n,' %s%s* %s = (%s%s*)%s_c;'%(cv,T,n,cv,T,n)); put('u32 %s_c'%n,' %s%s* %s = (%s%s*)%s_c;'%(cv,T,n,cv,T,n))
        if 'static' not in m[1] and ' f' not in ' '+m[2] and 'const' not in m[4] and '::' not in m[2] and not m[2].startswith('operator'):
            pass
    # members volatile
    for m in re.finditer(r'\b(?:struct|union)\s+(\w+)\s*(?::[^{};]*)?\{',s):
        e=body_end(s,m.end()-1); i=m.end()-1; d=0; pos=i
        for q in MEM.finditer(s,i,e):
            if q[2].split()[0] in KW: continue
            # only at depth 1
            if s.count('{',i,q.start())-s.count('}',i,q.start())+ (0) not in (0,1): continue
            t=q[2]; st=q[3].replace(' ','')
            r=q[1]+(t+st+' volatile ' if st else 'volatile '+t+' ')+q[5]+q[6]
            out.append(s[:q.start()]+r+s[q.end():])
    return out
def run(a,files):
    c=[]
    for f in files:
        t=open(f).read()
        if t not in c: c.append(t)
    best=None
    for fl,pre in ((['-O2'],'u2'),(['-O3'],'o3')) if int(a,16)<0xb8b000 else ((['-O3','-fno-strict-aliasing','-fno-exceptions'],'hk3'),):
        r,_=bat.score(a,c[:30],fl=fl); m=min(r)
        if best is None or m<best[0]: best=(m,fl,pre,c[r.index(m)])
    m0,fl,pre,s=best
    if m0>MX or m0==0 or m0<int(os.environ.get('MN','0')): return
    st=m0
    for rnd in range(4):
        V=variants(s)[:220]
        if not V: return
        r,_=bat.score(a,V,fl=fl); m=min(r)
        if m>=m0: break
        m0,s=m,V[r.index(m)]
        if m==0: break
    if m0<st:
        print(a,pre,st,'->',m0,flush=True)
        open(S+('/gm/%s_%s.cpp'%(pre,a) if m0==0 else '/keep/cv_%s.cpp'%a),'w').write(s)
if __name__=='__main__':
    lo,hi=int(sys.argv[1],16),int(sys.argv[2],16); k,n=(map(int,sys.argv[3].split('/'))) if len(sys.argv)>3 else (0,1)
    fs={}
    for f in glob.glob(S+'/best/*.cpp')+glob.glob(S+'/tym/p*_*.cpp')+glob.glob(S+'/keep/*.cpp'):
        a=f[-12:-4]
        if re.fullmatch('[0-9a-f]{8}',a) and lo<=int(a,16)<hi and a not in have: fs.setdefault(a,[]).append(f)
    for i,a in enumerate(sorted(fs)):
        if i%n==k:
            try: run(a,sorted(fs[a],key=os.path.getmtime,reverse=True))
            except Exception as e: print(a,'err',repr(e)[:80],flush=True)
    print('done',len(fs))
