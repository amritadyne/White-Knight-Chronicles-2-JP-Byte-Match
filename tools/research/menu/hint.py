# hint.py OUTDIR LIST LIM: near misses whose only fault is a branch laid out the wrong way (beq/bne swapped, epilogue in the other place).
# Tries on every condition: ({ bool c_ = x; c_; }), __builtin_expect(x, 0/1), x cast to a pointer or an integer, Bt_(x) for flags,
# the two arms swapped, return types and flags; hill climbing. LIST has lines "score file"
import sys,re,os; sys.path.insert(0,'tools/research/menu'); import vary,fast
from concurrent.futures import ThreadPoolExecutor
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
def close(s,i):
    d=0
    for j in range(i,len(s)):
        if s[j]=='(': d+=1
        elif s[j]==')':
            d-=1
            if d==0: return j
    return -1
def splt(c):  # top-level && || pieces with offsets
    P=[];d=0;st=0;i=0
    while i<len(c):
        if c[i] in '([': d+=1
        elif c[i] in ')]': d-=1
        elif d==0 and c[i:i+2] in ('&&','||'): P.append((st,i)); st=i+2; i+=1
        i+=1
    P.append((st,len(c))); return P
def tests(s,b):
    for m in re.finditer(r'\b(if|while) \(',s[b:]):
        i=b+m.end()-1; j=close(s,i)
        if j<0: continue
        for x,y in splt(s[i+1:j]): yield i+1+x,i+1+y
    for m in re.finditer(r'(\(|= |return )(!?[\w>.\[\]*-]+(?: [!=]= 0)?) \? ',s[b:]): yield b+m.start(2),b+m.end(2)
def muts0(s):
    m=re.search(r'\bfn_@A\([^)]*\)[^{;]*\{',s)
    if not m: return
    b=m.end()
    for x,y in tests(s,b):
        c=s[x:y]; t=c.strip(); l=c[:len(c)-len(c.lstrip())]; r=c[len(c.rstrip()):]
        q=re.match(r'^(.*?) ([!=]=) (?:\(int\)\(0\)|0)$',t); 
        if q: e,op=q[1],q[2]
        elif re.search(r' [<>=!&|+-]=? ',t): continue
        elif t.startswith('!'): e,op=t[1:],'=='
        else: e,op=t,'!='
        k=re.match(r'^\((?:int|u32|void\*)\)\((.*)\)$',e)
        if k and close(e,e.index('(',2 if e[0]=='(' else 0))==len(e)-1: e=k[1]
        for T in ('(void*)','(int)','(u32)',''): 
            n='%s(%s) %s 0'%(T,e,op)
            if n!=t: yield s[:x]+l+n+r+s[y:]
    # return type
    h=re.search(r'([\w*]+) fn_@A\(',s)
    if h and h[1]!='void':
        for T in ('void*','int','u32','u8','bool'):
            if T==h[1]: continue
            u=s[:h.start(1)]+T+s[h.end(1):b]+re.sub(r'\breturn ([^;]+);',lambda z:'return (%s)(%s);'%(T,z[1]),s[b:])
            yield u
def muts(s):
    m=re.search(r'\bfn_@A\([^)]*\)[^{;]*\{',s)
    if not m: return
    b=m.end()
    for x,y in tests(s,b):
        c=s[x:y]; t=c.strip(); l=c[:len(c)-len(c.lstrip())]; r=c[len(c.rstrip()):]
        if '__builtin_expect' in t: continue
        for k in (0,1): yield s[:x]+l+'__builtin_expect((%s) != 0, %d)'%(t,k)+r+s[y:]
        yield s[:x]+l+'({ bool c_ = %s; c_; })'%t+r+s[y:]
        yield s[:x]+l+'tst_(%s)'%t+r+s[y:] if 'tst_' in s else s[:s.index('extern "C"')]+'static inline bool tst_(bool c) { return c; } '+s[s.index('extern "C"'):x]+l+'tst_(%s)'%t+r+s[y:]
    m=re.search(r'// flags: (.*)',s); cur=m[1].split()
    for g in ('-fno-guess-branch-probability','-fno-reorder-blocks','-fno-if-conversion','-fno-if-conversion2','-fno-tree-vrp','-fno-thread-jumps','-fno-crossjumping'):
        yield s[:m.start(1)]+' '.join([c for c in cur if c!=g] if g in cur else cur+[g])+s[m.end(1):]
muts1=muts
def muts(s):
    yield from muts1(s)
    yield from muts0(s)
    m=re.search(r'\bfn_@A\([^)]*\)[^{;]*\{',s)
    if not m: return
    b=m.end()
    for x,y in tests(s,b):  # double negation / inverted sense for the two-armed if and ?:
        t=s[x:y].strip()
        q=re.match(r'if \(\Z',s[max(0,x-4):x])
        j=y+1
        if s[y:y+3]==') {':
            d=0
            for k in range(y+2,len(s)):
                if s[k]=='{': d+=1
                elif s[k]=='}':
                    d-=1
                    if d==0: break
            A=s[y+2:k+1]
            if s[k+1:k+8]==' else {':
                d=0
                for e in range(k+7,len(s)):
                    if s[e]=='{': d+=1
                    elif s[e]=='}':
                        d-=1
                        if d==0: break
                yield s[:x]+'!(%s)) '%t+s[k+7:e+1]+' else '+A+s[e+1:]
            elif re.search(r'return[^;]*;[ }]*$',A):   # if (c) {.. return} rest  ->  if (!c) {rest} A
                d=0
                for e in range(k+1,len(s)):
                    if s[e]=='{': d+=1
                    elif s[e]=='}':
                        d-=1
                        if d<0: break
                R=s[k+1:e]
                if re.search(r'return[^;]*;[ }]*$',R): yield s[:x]+'!(%s)) {'%t+R+'} '+A+s[e:]
    for m2 in re.finditer(r'inline bool (B\w+)\((\w+) v\)',s):
        for t in ('u8','int','s64','u32','bool','u64'):
            if t!=m2[2]: yield s[:m2.start(2)]+t+s[m2.end(2):]
    for x,y in tests(s,b):
        c=s[x:y]; t=c.strip(); n='!' if t.startswith('!') else ''; t=t[len(n):]
        if re.search(r' [<>=!&|+-]=? |c_|expect',t): continue
        H='inline bool Bt_(u8 v) { return v; } '
        k=s.index('extern "C"')
        yield (s[:x] if 'Bt_(' in s else s[:k]+H+s[k:x])+n+'Bt_(%s)'%t+s[y:]
    for t in ('bool','int','u8'):
        for m in re.finditer(r'\{ bool c_ = ',s): 
            if t!='bool': yield s[:m.start()]+'{ %s c_ = '%t+s[m.end():]
def inv(d):
    B=re.compile(r'\b(beq|bne)(lr)?[+-]? ?(cr\d)?')
    a=re.findall(r'^\*\s+\d+ (beq|bne)',d,re.M); c=re.findall(r'\| (beq|bne)',d); return bool(a and c)
def run(z0,f):
    a=os.path.basename(f)[:8]; s=vary.resolve(open(f).read())
    d=fast.run(s,True)
    if os.environ.get('INV','1')=='1' and not inv(d): return
    if '@A' not in s: s=s.replace(a,'@A').replace('// for: @A','// for: '+a)
    if vary.score(s)[0]>z0+1e-6: print(a,'norm'); return
    z=z0; seen={s}; n=0
    while n<700:
        C=[]
        for t in muts(s):
            if t not in seen: seen.add(t); C.append(t)
        if not C: break
        b=(z,None)
        for t in C[:300]:
            n+=1; y=vary.score(t)[0]
            if y<b[0]: b=(y,t)
            if y==0: break
        if not b[1]: break
        z,s=b
        if z==0: break
    print(a,'%.3f %.3f'%(z0,z),n,flush=True)
    if z<z0: open('%s/%s.cpp'%(OUT,a),'w').write(s)
    if z==0: open('build/try/ti/done/%s.cpp'%a,'w').write(s)
L=[l.split() for l in open(sys.argv[2])]; L=[(float(a),b) for a,b in L if float(a)<=float(sys.argv[3])]
def g(x):
    try: run(*x)
    except Exception as e: print(x[1],repr(e)[:100],flush=True)
with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,L))
print('END')
