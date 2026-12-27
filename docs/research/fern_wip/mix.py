# joint climber: field/param/local types + statement moves.  mix.py FILES  (env FL, RND rounds, N per round, SEED)
import bat,os,re,sys,random,time
S=os.environ['S']; FL=os.environ.get('FL','-O2').split(); RND=int(os.environ.get('RND','10')); N=int(os.environ.get('NP','120'))
T=['u32','int','void*','char*','u32','char*','u16*','s8','u8','bool','u16','long long']
BASE=r'ua|unsigned int|unsigned char|unsigned short|signed char|u32|int|s32|void\*|char\*|const char\*|u8|s8|bool|u16|s16'
def mt(s,R):
    u=mt_(s,R)
    if u and re.search(r'\bua ',u) and 'typedef u32 __attribute__' not in u: u=u.replace('#include "wkc2.h"\n','#include "wkc2.h"\ntypedef u32 __attribute__((may_alias)) ua; // read and written through a union in the original\n',1)
    return u
def mt_(s,R):
    e=s.index('// as'); M=list(re.finditer(r'(?<=[{;(,] )('+BASE+r'|[A-Z]\w*\*) (?=\w+\s*(?:[;,)=]))',s[:e]))
    if not M: return None
    m=R.choice(M); w=m[1]
    if w in ('u8','s8','bool','unsigned char','signed char'): c=['u8','s8','bool']
    elif w in ('u16','s16','unsigned short'): c=['u16','s16']
    else: c=['u32','int','void*','char*','ua','const char*','u16*','ua']
    # split a list field
    r=re.match(r'(\w+(?:, \w+)+);',s[m.end():e])
    if r and '*' not in w and R.random()<.7:
        ns=r[1].split(', '); i=R.randrange(len(ns)); t=R.choice(c); parts=[]
        if ns[:i]: parts.append('%s %s;'%(w,', '.join(ns[:i])))
        parts.append('%s %s;'%(t,ns[i]))
        if ns[i+1:]: parts.append('%s %s;'%(w,', '.join(ns[i+1:])))
        return s[:m.start()]+' '.join(parts)+s[m.end()+r.end():]
    return s[:m.start()]+R.choice(c)+s[m.end(1):]
ST=re.compile(r'(?<=[{};] )([^{};]*;)')
def ms(s,R):
    e=s.index('// as'); lo=s.find('struct'); M=[m for m in ST.finditer(s,0,e) if not re.match(r'(struct|extern|typedef|return|static|virtual|template|break|continue|goto|else|case|if|for|while|do\b|#)',m[1]) and ('=' in m[1] or '(' in m[1] or '++' in m[1])]
    P=[(a,b) for a,b in zip(M,M[1:]) if b.start()-a.end()==1]
    if not P: return None
    a,b=R.choice(P); return s[:a.start()]+b[1]+' '+a[1]+s[b.end():]
def mv(s,R):
    # move a statement several places inside its run
    for _ in range(R.choice((2,3,4))):
        t=ms(s,R)
        if t is None: return None
        s=t
    return s
def mo(s,R):
    # swap operands of a + b / a == b between simple operands
    e=s.index('// as'); M=list(re.finditer(r'(?<=[(= ,])([\w.>\-\[\]]+) (\+|\||==|!=|&) ([\w.>\-\[\]]+)(?=[;), ])',s[:e]))
    if not M: return None
    m=R.choice(M); return s[:m.start()]+m[3]+' '+m[2]+' '+m[1]+s[m.end():]
def ra(s,R):
    e=s.index('// as'); M=list(re.finditer(r'(\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)|[\w.>\-]+) ([|+]) (\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)|[\w.>\-]+)(?=[;), ])',s[:e]))
    if not M: return None
    m=R.choice(M); a,o,b=m[1],m[2],m[3]
    k=R.random()
    if k<.5: r='%s %s %s'%(b,o,a)
    elif k<.8 and ' %s '%o in b and b[0]=='(':
        x=b[1:-1].split(' %s '%o)
        if any(q.count('(')!=q.count(')') for q in x): r='%s %s %s'%(b,o,a)
        else: r='(%s %s %s) %s %s'%(a,o,x[0],o,(' %s '%o).join(x[1:]))
    else: r='(%s %s %s)'%(a,o,b)
    return s[:m.start()]+r+s[m.end():]
def run(p):
    s=open(p).read(); a=re.search(r'// as \S+ ([0-9a-f]{8})',s)[1]; R=random.Random(int(os.environ.get('SEED','1'))); fl=FL+['-fpermissive']; t0=time.time()
    try: b=bat.score(a,[s],fl=fl)[0][0]
    except Exception: print(a,'?'); return
    b0=b; seen={s:b}; pool=[(b,s)]
    for k in range(RND):
        L=[]
        for _ in range(N*3):
            t=R.choice(pool)[1]
            for _ in range(R.choice((1,1,2,2,3))):
                u=R.choice((mt,mt,ms,mv,mo,ra))(t,R)
                if u: t=u
            if t not in seen: seen[t]=999; L.append(t)
            if len(L)>=N: break
        if not L: break
        r,_d=bat.score(a,L,fl=fl)
        for x,y in zip(L,r): seen[x]=y; pool.append((y,x))
        pool.sort(key=lambda z:z[0]); pool=pool[:14]
        if pool[0][0]==0: break
        if time.time()-t0>float(os.environ.get('MXT','90')): break
    b,s=pool[0]; print(a,b0,'->',b,round(time.time()-t0),flush=True)
    if b<b0:
        st=bat.score(a,[s],fl=FL)[0][0]; open(S+'/tym/%s%s.cpp'%('' if st==0 else 'p%d_'%b,a),'w').write(s)
if __name__=='__main__':
    for p in sys.argv[1:]:
        try: run(p)
        except Exception as e: print(p[-12:],repr(e)[:100],flush=True)
