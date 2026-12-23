"""mut.py LO HI [MAX [ROUNDS]]: hill-climb collected near misses with the source forms the -O3 classes use."""
import os,re,sys,random,pickle,itertools
S=os.environ['S']; sys.path.insert(0,S)
import sweep
from tr2 import V as rets
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import r1
from concurrent.futures import ThreadPoolExecutor
SS=list(r1.SS); AA=list(r1.AA)
def one_of(L):
    def g(s):
        for a in L:
            if a in s:
                for b in L:
                    if b!=a: yield s.replace(a,b)
                return
    return g
INIT=re.compile(r'\b(\w+)\(([^()]*)\) : ((?:\w+\([^()]*\)(?:, )?)+) \{\}')
def init2body(s):
    for m in INIT.finditer(s):
        L=re.findall(r'(\w+)\(([^()]*)\)',m[3])
        if not all(b for a,b in L): continue
        st=['%s = %s;'%x for x in L]
        yield s[:m.start()]+'%s(%s) { %s }'%(m[1],m[2],' '.join(st))+s[m.end():]
        yield s[:m.start()]+'%s(%s) { %s }'%(m[1],m[2],' '.join(reversed(st)))+s[m.end():]
BODY=re.compile(r'\b(B\w+|A\w+|O\w+|S\w+|K\w+|P\w+|D\w*)\(([^()]*)\) \{ ((?:\w+ = \w+; )+)\}')
def body2init(s):
    for m in BODY.finditer(s):
        L=re.findall(r'(\w+) = (\w+);',m[3]); yield s[:m.start()]+'%s(%s) : %s {}'%(m[1],m[2],', '.join('%s(%s)'%x for x in L))+s[m.end():]
DECL=re.compile(r'\b(u16|u32|int|float|u8) (\w+(?:, \w+)+);')
def decls(s):
    i=s.rfind('\n',0,s.rfind('// as')-1)
    for m in DECL.finditer(s,max(i,0)):
        n=m[2].split(', ')
        if len(n)>4: continue
        for p in itertools.permutations(n):
            if list(p)!=n: yield s[:m.start()]+'%s %s;'%(m[1],', '.join(p))+s[m.end():]
def loops(s):
    m=re.search(r'for \(bool (\w+) = (fn_\w+\([^;]*\)); \1; \1 = \2\)',s)
    if m: yield s.replace(m[0],'while (%s)'%m[2])
    m=re.search(r'while \((fn_\w+\((?:[^()]|\([^()]*\))*\))\)',s)
    if m: yield s.replace(m[0],'for (bool mq = %s; mq; mq = %s)'%(m[1],m[1]))
def elts(s):
    for m in re.finditer(r'\bAr<(\w+\*?)> (a\d+)',s):
        for t in ('int','Op','Rx*','Bf','float'):
            if t!=m[1] and (t!='Bf' or 'struct Bf' in s) and (t!='Rx*' or 'Rx' in s): yield s[:m.start()]+'Ar<%s> %s'%(t,m[2])+s[m.end():]
def member(s):
    # types of plain members, inside struct bodies
    for m in re.finditer(r'(?<=[;{] )(int|u32|void\*|float|bool|u8|Op) (\w+(?:, \w+)*);',s[:s.rfind('// as')]):
        if '(' in s[max(0,m.start()-3):m.start()]: continue
        for t in {'int':('u32','void*'),'u32':('int','void*'),'void*':('int','Op'),'float':(),'bool':('u8',),'u8':('bool',),'Op':('void*',)}[m[1]]:
            nm=m[2] if '*' not in t else m[2].replace(', ',', *')
            yield s[:m.start()]+'%s %s;'%(t if '*' not in t or ',' not in m[2] else t[:-1]+' *'+'',nm)+s[m.end():]
CH=re.compile(r'struct (B\w*) : (stub_C) \{ (Bf b; )?\1\(\) \{\} virtual ~\1\(\)( \{\}|;)')
def chain(s):
    m=CH.search(s)
    if not m: return
    n,bf,vd=m[1],m[3] or '',m[4]
    e=s.index('};',m.end())+2; rest=s[m.end():e]
    for l in ('struct Aq : stub_C { %sAq() {} virtual ~Aq() {} };\nstruct %s : Aq { %s() {} virtual ~%s()%s'%(bf,n,n,n,vd),
              'struct Aq : stub_C { %sAq() {} virtual ~Aq() {} };\nstruct %s : Aq { %s() {} virtual ~%s() {}'%(bf,n,n,n),
              'struct Aq : stub_C { Aq() {} virtual ~Aq() {} };\nstruct %s : Aq { %s%s() {} virtual ~%s() {}'%(n,bf,n,n)):
        yield s[:m.start()]+l+s[m.end():]
    if not bf:
        k=s.find(': %s { Bf b; '%n)
        if k>0: yield s[:m.start()]+m[0].replace('{ ','{ Bf b; ',1)+s[m.end():k]+s[k:].replace(': %s { Bf b; '%n,': %s { '%n,1)
    yield s[:m.start()]+m[0][:-len(vd)]+(' {}' if vd==';' else ';')+s[m.end():]
def ffp(s):
    for m in re.finditer(r'&(\w+->a\d+)(?=[,)])',s): yield s[:m.end()]+'.cap'+s[m.end():]
    for m in re.finditer(r'&(\w+->a\d+)\.cap(?=[,)])',s): yield s[:m.start()]+'&'+m[1]+s[m.end():]
def temps(s):
    for m in re.finditer(r'\{ Op (\w)\(((?:[^();]|\([^();]*\))*)\); (fn_\w+)\(([^;]*), \1\); \}',s): yield s[:m.start()]+'%s(%s, Op(%s));'%(m[3],m[4],m[2])+s[m.end():]
    for m in re.finditer(r'(fn_\w+)\(([^;()]*), Op\(((?:[^();]|\((?:[^();]|\([^();]*\))*\))*)\)\);',s): yield s[:m.start()]+'{ Op zq(%s); %s(%s, zq); }'%(m[3],m[1],m[2])+s[m.end():]
def cases(s):
    L=list(re.finditer(r'case \d+: (?:[^{};]*; break;|\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\})',s))
    for a,b in zip(L,L[1:]):
        if s[a.end():b.start()].strip()=='': yield s[:a.start()]+b[0]+s[a.end():b.start()]+a[0]+s[b.end():]
def stmts(s):
    i=s.rfind('\n',0,s.rfind('\n// as')); i=max(i,0)
    L=list(re.finditer(r'(?<=[;{}] )[^;{}]*[=(][^;{}]*;(?= )',s[i:]))
    for a,b in zip(L,L[1:]):
        if a.end()+1==b.start() and not re.match(r'(for|return|case|break|while|if|else|default)',a[0].strip()) and not re.match(r'(return|break|else|case|default)',b[0].strip()):
            yield s[:i+a.start()]+b[0]+' '+a[0]+s[i+b.end():]
def params(s):
    m=re.search(r'\n(\S[^\n]*\bf\()([^)]*)\)(?= \{[^\n]*\n// as)',s)
    return ()
OPD=['~Op() { if (p) { fn_00b2decc(p); p = 0; } }','~Op() { if (p) fn_00b2decc(p); }','~Op() { if (p) { fn_00b2decc(p); } p = 0; }']
ARC=['Ar() : cap(0), n(0), d(0) {}','Ar() { cap = 0; n = 0; d = 0; }','Ar() { d = 0; n = 0; cap = 0; }','Ar() : cap(0), n(0) { d = 0; }']
BFC=['Bf() : n(0), p(0) {}','Bf() { n = 0; p = 0; }','Bf() { p = 0; n = 0; }']
def rr(s): return (t for _,t in rets(s))
M=dict(set=one_of(SS),asg=one_of(AA),opd=one_of(OPD),arc=one_of(ARC),bfc=one_of(BFC),i2b=init2body,b2i=body2init,decl=decls,loop=loops,elt=elts,mem=member,chain=chain,ffp=ffp,tmp=temps,case=cases,stm=stmts,ret=rr)
def muts(s):
    seen={s}
    for k,g in M.items():
        try:
            for t in g(s):
                if t not in seen: seen.add(t); yield k,t
        except Exception: pass
def fl(k):
    a=int(k,16); return ['-O3'] if a<0xb8b000 or 0xc5f000<=a<0xc86000 else sweep.HK
if __name__=='__main__':
    from tr1 import A as A0; A={k:[(l,s) for s,l in d.items()] for k,d in A0.items()}; done=set(open(S+'/m_now.txt').read().split())
    import glob
    have={os.path.basename(p)[:8] for p in glob.glob(S+'/hkok/*.cpp')}
    ks=sorted(k for k in A if k not in done and k not in have); lo,hi=int(sys.argv[1]),int(sys.argv[2]); mx=float(sys.argv[3]) if len(sys.argv)>3 else 60; rounds=int(sys.argv[4]) if len(sys.argv)>4 else 6
    print(len(ks),flush=True); W=int(os.environ.get('NW','4')); base=0
    for k in ks[lo:hi]:
        sweep.flags(fl(k)); L=[]; seen=set()
        for l,s in reversed(A[k]):
            if s not in seen: seen.add(s); L.append((l,s))
            if len(L)>=40: break
        with ThreadPoolExecutor(W) as p:
            run=lambda c:sorted(p.map(sweep.one,[(k,600+i,l,s) for i,(l,s) in enumerate(c)]),key=lambda x:x[0])
            r=run(L); sc=r[0][0]; b0=sc; D=dict(L); 
            if sc>mx: continue
            beam=[D[x[1]] for x in r[:2]]; path=[]; tried=set(beam)
            for q in range(rounds):
                c=[]
                for bi,b in enumerate(beam):
                    for m,t in muts(b):
                        if t not in tried: tried.add(t); c.append((m+str(len(c)),t))
                if len(c)>160: random.Random(q).shuffle(c); c=c[:160]
                if not c: break
                r=run(c); D=dict(c)
                if r[0][0]==0: sc=0; path.append(r[0][1]); sweep.keep(r[0][2],k); break
                if r[0][0]<sc: sc=r[0][0]; path.append(r[0][1]); beam=[D[x[1]] for x in r[:2]]; open(S+'/hkok/near_%s.txt'%k,'w').write(beam[0])
                elif q>0: break
                else: beam=[D[x[1]] for x in r[:3] if x[0]==sc] or beam
        print(k,b0,'->',sc,path,'KEPT' if sc==0 else '',flush=True)
