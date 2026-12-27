"""auto2.py [ADDR...]: hill-climb keep/hj_ADDR.cpp with small mutations, scored with bat.score (many variants per compile)"""
import os,re,sys,random,time; S=os.environ['S']; os.environ.setdefault('FL','-O3 -fno-strict-aliasing -fno-exceptions')
import bat,auto,kp
from ptype import split
CMP={'<':'>','>':'<','<=':'>=','>=':'<=','==':'==','!=':'!='}
def last(s):
    e=s.rindex('// as'); b=s.rstrip()[:e]; L=s[:e].rstrip().split('\n'); a=len('\n'.join(L[:-1]))+1 if len(L)>1 else 0
    return a,e
def m_cmp(s):
    L=[m for m in re.finditer(r'(?<=[(&|] )?(?<![\w>.])((?:[\w.]|->|\[\w+\]|\(\))+) (<=|>=|==|!=|<|>) ((?:[\w.]|->|\[\w+\])+)(?=[;)&| ])',s)]
    if not L: return
    m=random.choice(L); return s[:m.start()]+'%s %s %s'%(m[3],CMP[m[2]],m[1])+s[m.end():]
def m_inv(s):
    # if (c) A else B  -> if (!(c)) B else A
    L=[m for m in re.finditer(r'if \(([^(){};]+(?:\([^()]*\)[^(){};]*)*)\) \{([^{}]*)\} else \{([^{}]*)\}',s)]
    if not L: return
    m=random.choice(L); return s[:m.start()]+'if (!(%s)) {%s} else {%s}'%(m[1],m[3],m[2])+s[m.end():]
def m_base(s):
    # name a member (array base, pointer) in a local first
    a,e=last(s); k=s.find('{',a)
    if k<0: return
    bd=s[k+1:e]; q=auto.stmts(bd); 
    if not q: return
    x,y=random.choice(q); t=bd[x:y]; L=list(re.finditer(r'(?<![\w.>])(m_\d+|\w+(?:->|\.)m_\d+|\w+(?:->|\.)[a-z])(?![\w(])',t))
    if not L or re.match(r'\s*(else|return|case)',t): return
    m=random.choice(L); n='b%d'%random.randrange(1000); w=t[m.end():].lstrip()
    if re.match(r'(=[^=]|\+=|-=|\+\+|--|\|=|&=)',w): return
    ref=random.choice(('','&'))
    return s[:k+1]+bd[:x]+' __typeof__(%s)%s %s = %s;'%(m[1],ref,n,m[1])+t[:m.start()]+n+t[m.end():]+bd[y:]+s[e:]
def m_ftype(s):
    # by value / reference locals
    L=list(re.finditer(r'(?<=[;{] )(const )?([A-Z]\w*|u32|int|u16|u8|float)(&?) (\w+) = ',s))
    if not L: return
    m=random.choice(L); return s[:m.start()]+'%s%s%s %s = '%('' if m[1] and random.random()<.5 else 'const ',m[2],'' if m[3] else '&',m[4])+s[m.end():]
def m_asg(s):
    L=list(re.finditer(r'(?<=[;{] )([\w.>\[\]-]+) (=) ([\w.>\[\]-]+); ([\w.>\[\]-]+) = \3;',s)); 
    if L:
        m=random.choice(L); return s[:m.start()]+'%s = %s = %s;'%(random.choice(((m[1],m[4]),(m[4],m[1])))+(m[3],))+s[m.end():]
def m_int(s):
    # signedness / width of a parameter or member in casts
    L=list(re.finditer(r'\((u32|int)\)',s))
    if not L: return
    m=random.choice(L); return s[:m.start()]+'(%s)'%random.choice([x for x in('u32','int','u64','long') if x!=m[1]])+s[m.end():]
def m_split(s):
    # a = b op c -> { T t = b; a = t op c }
    L=list(re.finditer(r'(?<=[;{] )(const )?(int|u32|float) (\w+) = ([\w.>\[\]-]+) ([+*-]) ([^;]+);',s))
    if not L: return
    m=random.choice(L); return s[:m.start()]+'%s %s = %s; %s %s= %s;'%(m[2],m[3],m[4],m[3],m[5],m[6])+s[m.end():]
def m_inl(s):
    return auto.m_const(s)
MU=[(auto.m_type,2),(auto.m_ref,3),(auto.m_swap,7),(auto.m_loop,1),(auto.m_plus,3),(auto.m_const,4),(auto.m_temp,1),(m_cmp,3),(m_inv,1),(m_base,4),(m_ftype,3),(m_asg,1),(m_int,1),(m_split,2)]
MF=[f for f,w in MU for _ in range(w)]
def mut(s):
    for _ in range(random.choice((1,1,1,2,2,3))):
        try: r=random.choice(MF)(s)
        except Exception: r=None
        if r and r!=s: s=r
    return s
def go(a):
    random.seed(hash(a)^int(os.environ.get('SEED','1'))); f=S+'/keep/hj_%s.cpp'%a; s=open(f).read(); b0=bat.score(a,[s],w=1)[0][0]
    if b0>=990: return a,b0,b0
    P=[(b0,s)]; seen={s}; R=int(os.environ.get('ROUNDS','14')); st=0
    for r in range(R):
        c=[]
        for _ in range(200):
            if len(c)>=30: break
            q=mut(random.choice(P[:1]*3+P)[1])
            if q not in seen: seen.add(q); c.append(q)
        if not c: break
        try: sc=bat.score(a,c,w=1)[0]
        except Exception: continue
        o=P[0][0]; P=sorted(P+[(x,t) for x,t in zip(sc,c) if x<990],key=lambda x:(x[0],len(x[1])))[:8]
        if P[0][0]==0: break
        st=0 if P[0][0]<o else st+1
        if st>=int(os.environ.get('STALL','8')): break
    if P[0][0]==0 and kp.keep(a,P[0][1]): return a,b0,0
    if P[0][0]<b0: open(f,'w').write(P[0][1])
    return a,b0,P[0][0]
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    A=sys.argv[1:]
    with ProcessPoolExecutor(int(os.environ.get('W','4'))) as p:
        for a,x,y in p.map(go,A):
            if y<x: print(a,x,'->',y,flush=True)
    print('done')
