"""auto.py [ADDR...]: hill-climb the best saved source of near misses with type, reference and order mutations."""
import os,re,sys,random,glob,pickle,json,time
from concurrent.futures import ProcessPoolExecutor
import sweep
S=os.environ['S']; ST=S+'/auto.pkl'
NEAR=json.load(open(S+'/near.json'))
def one(a): return sweep.one(a)[0]
def clean(p):
    t=open(p).read(); i=t.find('extern "C" void stub_any'); j=t.rfind('extern "C" void stub_any')
    return t
def bodyrange(s):
    e=s.rfind('// as'); return e
FIELD=re.compile(r'(?<=[;{] )(u32|int|void\*) (\w+(?:, \w+)*);')
def m_type(s):
    L=[m for m in FIELD.finditer(s) if s.rfind('struct ',0,m.start())>s.rfind('\n',0,m.start())-1 or 'struct' in s[s.rfind('\n',0,m.start()):m.start()]]
    if not L: return
    m=random.choice(L); n=m[2].split(', '); k=random.randrange(len(n)); t=random.choice([x for x in('u32','int','void*') if x!=m[1]])
    out=[]
    if n[:k]: out.append('%s %s;'%(m[1],', '.join(n[:k])) if m[1]!='void*' else ' '.join('void* %s;'%x for x in n[:k]))
    out.append('%s %s;'%(t,n[k]))
    if n[k+1:]: out.append('%s %s;'%(m[1],', '.join(n[k+1:])) if m[1]!='void*' else ' '.join('void* %s;'%x for x in n[k+1:]))
    return s[:m.start()]+' '.join(out)+s[m.end():]
FN=re.compile(r'([\w*&]+ \w+)\(([^()]*)\) (?:const )?\{ ')
def fnbody(s,m):
    d=1;i=m.end()
    while i<len(s) and d:
        d+= (s[i]=='{')-(s[i]=='}'); i+=1
    return m.end(),i-1
def m_ref(s):
    L=[m for m in FN.finditer(s) if re.search(r'(\w+)\* (\w+)',m[2])]
    if not L: return
    m=random.choice(L); a,b=fnbody(s,m); p=random.choice(re.findall(r'(const \w+|\w+)\* (\w+)',m[2])); t,x=p
    bd=s[a:b]
    if x+'->' not in bd: return
    r=random.random(); y=x+'_r'
    if y in bd: return
    if r<.4: nb='%s& %s = *%s; '%(t,y,x)+re.sub(r'(?<![\w>.])%s->'%x,y+'.',bd)
    elif r<.8:
        c=t if t.startswith('const') else 'const '+t
        nb='%s& %s = *%s; '%(c,y,x)+re.sub(r'(?<![\w>.])%s->(?!\w+(?:\[[^\]]*\])? *(?:=[^=]|\+|-[^>]|\+=))'%x,y+'.',bd)
    else: nb='%s* const %s = %s; '%(t,y,x)+re.sub(r'(?<![\w>.])%s->'%x,y+'->',bd)
    return s[:a]+nb+s[b:]
def stmts(bd):
    out=[];d=0;st=0
    for i,c in enumerate(bd):
        if c in '({[': d+=1
        elif c in ')}]':
            d-=1
        if d==0 and c==';': out.append((st,i+1)); st=i+1
        elif d==0 and c=='}': out.append((st,i+1)); st=i+1
    return out
def m_swap(s):
    L=list(FN.finditer(s))
    if not L: return
    m=random.choice(L[-3:] if random.random()<.6 else L); a,b=fnbody(s,m); bd=s[a:b]
    if random.random()<.4:
        blk=[x.start() for x in re.finditer(r'\{ ',bd)]
        if blk:
            q=random.choice(blk); d=0
            for i in range(q,len(bd)):
                d+=(bd[i]=='{')-(bd[i]=='}')
                if d==0: break
            a,b=a+q+2,a+i; bd=s[a:b]
    q=stmts(bd)
    if len(q)<2: return
    T=[bd[x:y].strip() for x,y in q]; tail=bd[q[-1][1]:]
    i=random.randrange(len(T)); j=i+random.choice((-1,1,1,-1,2,-2,3,-3))
    if not 0<=j<len(T): return
    if re.match(r'(return|if|for|while|else|break)\b',T[i]) and random.random()<.8: return
    T.insert(j,T.pop(i))
    return s[:a]+' '.join(T)+tail+(' ' if not tail.endswith(' ') else '')+s[b:]
def m_loop(s):
    L=list(re.finditer(r'for \((int|u32) ',s))
    if not L: return
    m=random.choice(L); return s[:m.start(1)]+('u32' if m[1]=='int' else 'int')+s[m.end(1):]
def m_plus(s):
    L=list(re.finditer(r'(?<=[(=,] )?\b([\w>.-]+(?:\[\w+\])?) ([+|&*]) ([\w>.-]+(?:\[\w+\])?)(?=[;),])',s))
    if not L: return
    m=random.choice(L); return s[:m.start()]+'%s %s %s'%(m[3],m[2],m[1])+s[m.end():]
def m_const(s):
    L=list(re.finditer(r'(?<=[;{] )(const )?(u32|int|u8|u16|[A-Z]\w*\*) (\w+) = ([^;{}]+);',s))
    if not L: return
    m=random.choice(L); r=random.random()
    if r<.35 and not m[1] and '*' not in m[2]: return s[:m.start()]+'const '+m[0]+s[m.end():]
    if r<.6 and m[2] in('u32','int'): return s[:m.start(2)]+('int' if m[2]=='u32' else 'u32')+s[m.end(2):]
    e=s.find('\n',m.end()); rest=s[m.end():e]
    if len(re.findall(r'\b%s\b'%m[3],rest))==1: return s[:m.start()]+re.sub(r'\b%s\b'%m[3],lambda _:'('+m[4]+')',rest).lstrip()+s[e:]
def m_temp(s):
    # name a loaded member before the statement that uses it
    L=list(re.finditer(r'(?<=[;{] )([^;{}]*?)(\w+->\w+)((?=[^=\w]|\s==)[^;{}]*;)',s))
    if not L: return
    m=random.choice(L)
    if re.match(r'(for|return|else|if|while|const|case)\b',m[1]) and random.random()<.7: return
    n='q%d'%random.randrange(1000)
    return s[:m.start()]+'u32 %s = %s; '%(n,m[2])+m[1]+n+m[3]+s[m.end():]
MU=[(m_type,5),(m_ref,3),(m_swap,5),(m_loop,1),(m_plus,2),(m_const,3),(m_temp,1)]
MF=[f for f,w in MU for _ in range(w)]
def mut(s):
    for _ in range(random.choice((1,1,1,2,2,3))):
        r=random.choice(MF)(s)
        if r and r!=s: s=r
    return s
if __name__=='__main__':
    sweep.flags(os.environ.get('FL','-O3').split()); random.seed(int(os.environ.get('SEED','1')))
    st=pickle.load(open(ST,'rb')) if os.path.exists(ST) else {}
    todo=sys.argv[1:] or list(NEAR); R=int(os.environ.get('ROUNDS','12')); B=int(os.environ.get('BATCH','32'))
    todo=[a for a in todo if not os.path.exists(S+'/hkok/%s.cpp'%a)]
    with ProcessPoolExecutor(int(os.environ.get('W','4'))) as ex:
        for a in todo:
            if a not in st:
                fs=[p for p in glob.glob('build/try/sw/%s_*.cpp'%a)]
                fs=sorted(fs)[:400]
                if not fs: print(a,'no source'); continue
                src=[]
                for p in fs:
                    t=open(p).read()
                    if t not in src: src.append(t)
                sc=list(ex.map(one,[(a,3000+i,'',re.sub(r'^'+re.escape(sweep.EX),'',t)) for i,t in enumerate(src)],chunksize=4))
                z=sorted(zip(sc,range(len(src))))[:3]; st[a]={'pool':[(x,re.sub(r'^'+re.escape(sweep.EX),'',src[i])) for x,i in z],'n':0}
            P=st[a]['pool']; b0=P[0][0]; seen={s for _,s in P}
            for r in range(R):
                if P[0][0]==0: break
                c=[]
                for _ in range(B*6):
                    if len(c)>=B: break
                    w=random.choice(P[:1]*3+P)
                    q=mut(w[1])
                    if q not in seen: seen.add(q); c.append(q)
                sc=list(ex.map(one,[(a,4000+i,'',t) for i,t in enumerate(c)],chunksize=2))
                P=sorted(P+[(x,t) for x,t in zip(sc,c) if x<999],key=lambda x:(x[0],len(x[1])))[:8]
            st[a]['pool']=P; st[a]['n']+=R
            pickle.dump(st,open(ST,'wb'))
            print(a,b0,'->',P[0][0],flush=True)
            if P[0][0]==0:
                open(S+'/hkok/%s.cpp'%a,'w').write(sweep.EX+P[0][1]); print('KEPT',a,flush=True)
