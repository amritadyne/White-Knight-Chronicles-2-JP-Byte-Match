# cto.py OUTDIR FILE...: hill climb over constructors written as real classes (`// as ._ZN..C1Ev @A`): the order of the statements of every
# constructor body (plain initialisers become statements first), int/float/s16 types of the zeroed members, separate declarations
import sys,re,os,random; sys.path.insert(0,'tools/research/menu'); import vary
from concurrent.futures import ThreadPoolExecutor
MAXN=int(os.environ.get('MAXN','1500')); ID=r'[A-Za-z]\w*(?:@A)?'
def close(s,i):
    o=s[i]; c={'{':'}','(':')'}[o]; d=0
    for p in range(i,len(s)):
        if s[p]==o: d+=1
        elif s[p]==c:
            d-=1
            if not d: return p
def units(b):
    R=[]; p=0
    while p<len(b):
        if b[p].isspace(): p+=1; continue
        q=p; d=0
        while q<len(b):
            ch=b[q]
            if ch=='(': q=close(b,q)
            elif ch=='{':
                q=close(b,q)
                if re.match(r'\s*else',b[q+1:]) or not re.match(r'\s*[;)]',b[q+1:]): 
                    if not re.match(r'\s*else',b[q+1:]): break
            elif ch==';':
                if not re.match(r'\s*else\b',b[q+1:]): break
            q+=1
        R.append(b[p:q+1].strip()); p=q+1
    return R
CT=re.compile(r'(?<![\w~.>])((?:(%s)::)?(%s))\(([^()]*)\)\s*(:(?!:)[^{;]*)?\{'%(ID,ID))
def blocks(s):
    for m in CT.finditer(s):
        if m[2] and m[2]!=m[3]: continue
        if not m[2] and not re.search(r'struct %s\b'%re.escape(m[3]),s): continue
        e=close(s,m.end()-1); yield m,e
def top(x):
    R=[]; d=0; c=''
    for ch in x:
        if ch in '([': d+=1
        if ch in ')]': d-=1
        if ch==',' and not d: R.append(c.strip()); c=''
        else: c+=ch
    return R+[c.strip()] if c.strip() else R
def norm(s):
    # one member per declaration, plain initialisers -> statements
    s=re.sub(r'(?<=[;{ ])((?:u|s)(?:8|16|32|64)|float|int|bool|vec) (\w+(?:\[\d+\])?(?:, \w+(?:\[\d+\])?)+);',lambda m:' '.join('%s %s;'%(m[1],v) for v in m[2].split(', ')),s)
    out=s; 
    for m,e in reversed(list(blocks(s))):
        if not m[5]: continue
        I=top(m[5][1:]); keep=[]; st=[]
        for x in I:
            k=re.match(r'(\w+)\((.*)\)$',x,re.S)
            if k and re.search(r'(?:(?:u|s)(?:8|16|32|64)|float|int|bool|\*) ?%s;'%k[1],s): st.append('%s = %s;'%(k[1],k[2]))
            else: keep.append(x)
        out=out[:m.start(5)]+((': '+', '.join(keep)+' ') if keep else '')+'{ '+' '.join(st)+out[m.end():]
    return out
def nb(s):
    R=[]
    for m,e in blocks(s):
        L=units(s[m.end():e]); n=len(L)
        for i in range(n):
            for j in range(n):
                if i==j or j==i-1: continue
                M=L[:]; x=M.pop(i); M.insert(j,x); R.append(s[:m.end()]+' '+' '.join(M)+' '+s[e:])
    for m in re.finditer(r'(?<=[;{ ])(u32|float|int) (\w+);',s):
        if re.search(r'(?<![\w.])%s = 0;'%m[2],s): R.append(s[:m.start(1)]+('u32' if m[1]=='float' else 'float')+s[m.end(1):])
    return R
DC=re.compile(r'struct D_@A( : [^{]*)? \{ (.*?)(D_@A\(\)); (.*?)\};',re.S); DD=re.compile(r'D_@A::D_@A\(\)\s*(:(?!:)[^{;]*)?\{')
def cuts(s):
    m=DC.search(s); d=DD.search(s)
    if not m or not d or 'M0_@A' in s: return []
    e=close(s,d.end()-1); L=[x.strip()+';' for x in m[2].split(';') if x.strip()]; U=units(s[d.end():e]); I=top(d[1][1:]) if d[1] else []
    nm=[re.search(r'(\w+)(?:\[[^;]*\])?;$',x)[1] for x in L]; R=[]
    base=(m[1] or '')[3:]
    for c in range(1,len(L)+1):
        if nm[c-1][0]=='p' and nm[c-1].endswith('_'): continue
        A=set(nm[:c]); one=lambda x:(re.match(r'(?:for \([^)]*\) )?\*?(\w+)',x) or [0,''])[1]
        ia=[x for x in I if re.match(r'\w+(?:@A)?',x)[0] in A or '_@A' in re.match(r'\w+(?:@A)?',x)[0] or 'public '+re.match(r'\w+(?:@A)?',x)[0] in base]; ib=[x for x in I if x not in ia]
        ua=[x for x in U if one(x) in A]; ub=[x for x in U if one(x) not in A]
        if not ua and len(ia)<=1 and c<len(L): pass
        vt='virtual ~M0_@A() {} ' if '~D_@A' in m[4] else 'virtual void k(); '
        M='struct M0_@A%s { %s M0_@A() %s{ %s } %s};\nstruct D_@A : M0_@A { %s D_@A(); %s};'%(m[1] or '',' '.join(L[:c]),': '+', '.join(ia)+' ' if ia else '',' '.join(ua),vt,' '.join(L[c:]),m[4])
        if base and not ia[:0]:
            fb=[x for x in ia if x not in [y for y in I if (re.match(r'\w+(?:@A)?',y)[0] in A)]]; fm=[x for x in ia if x not in fb]
            pad=[x for x in L[:c]]
            M2='struct Z0_@A { %s Z0_@A() %s{ %s } };\nstruct D_@A : %s, Z0_@A { %s D_@A(); %s};'%(' '.join(pad),': '+', '.join(fm)+' ' if fm else '',' '.join(ua),base.strip(),' '.join(L[c:]),m[4])
            I2=fb+ib; N2='D_@A::D_@A() %s{ %s '%(': '+', '.join(I2)+' ' if I2 else '',' '.join(ub))
            R.append(s[:m.start()]+M2+s[m.end():d.start()]+N2+s[e:])
        N='D_@A::D_@A() %s{ %s '%(': '+', '.join(ib)+' ' if ib else '',' '.join(ub))
        R.append(s[:m.start()]+M+s[m.end():d.start()]+N+s[e:])
    for m in re.finditer(r'(?<=[;{ ])(u8|bool) (\w+);',s):
        R.append(s[:m.start(1)]+('u8' if m[1]=='bool' else 'bool')+s[m.end(1):])
    return R
def run(f):
    s=vary.resolve(open(f).read()); r=[climb(f,s)]
    a=re.search(r'// for: (\w+)',s)[1]
    if r[0] and r[0][0]>0:
        n=norm(s); C=sorted((vary.score(t)[0],t) for t in cuts(n))
        for z,t in C[:int(os.environ.get('CUT','3'))]:
            if z<9: r.append(climb(f,t))
    r=[x for x in r if x]
    if not r: return
    z,s2=min(r); z0=vary.score(s)[0]
    o=sys.argv[1]; old='%s/%s.cpp'%(o,a); zo=vary.score(open(old).read())[0] if os.path.exists(old) else 99
    if z<z0 and z<zo:
        os.makedirs(o,exist_ok=True); open('%s/%s.cpp'%(o,a),'w').write(s2)
        if z==0: open('build/try/ti/done/%s.cpp'%a,'w').write(s2)
    print(a,z0,z,[x[0] for x in r],flush=True)
def climb(f,s):
    s=vary.resolve(s); a=re.search(r'// for: (\w+)',s)[1]; z0=vary.score(s)[0]; t=norm(s); z=vary.score(t)[0]
    if z>=9: t=s; z=z0
    if z>=9: return None
    if z>z0+.1: t=s; z=z0
    n=0; seen={t}; rnd=random.Random(int(a,16)+int(os.environ.get('SEED','0'))); stall=0; s0=s; s=t; b=(z,s) if z<z0 else (z0,s0)
    while n<MAXN and z>0:
        C=[t for t in nb(s) if t not in seen]; rnd.shuffle(C)
        if not C: break
        best=None; eq=[]
        for t in C:
            seen.add(t); n+=1; q=vary.score(t)[0]
            if q<z: best=(q,t); break
            if q==z: eq.append(t)
            if n>=MAXN: break
        if best: z,s=best; stall=0; b=min(b,(z,s))
        else:
            stall+=1
            if not eq or stall>10: break
            s=rnd.choice(eq)
    return b
if __name__=='__main__':
    def g(f):
        try: run(f)
        except Exception as e: print(f,repr(e)[:120],flush=True)
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,sys.argv[2:]))
