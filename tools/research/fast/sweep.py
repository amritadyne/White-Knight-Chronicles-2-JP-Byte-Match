"""sweep(addr, list of (label, source)): rank variants by an aligned instruction distance."""
import subprocess,re,difflib,os,sys
from concurrent.futures import ThreadPoolExecutor
os.makedirs('build/try/sw',exist_ok=True)
EX='extern "C" void stub_any();\n'
FLAGS=[]
def blk(o,addr):
    # only the target function's part of try.py's output
    p=re.split(r'(?m)^(?=[0-9a-f]{8} +[0-9.]+%)',o)
    q=[x for x in p if x.startswith(addr)]
    return q[0] if q else o
def one(a):
    addr,i,lab,src=a
    f=f'build/try/sw/{addr}_{i}.cpp'; open(f,'w').write(EX+src)
    t=subprocess.run(['python3','tools/try.py',f,'-d']+FLAGS,capture_output=True,text=True); o=blk(t.stdout,addr)+t.stderr
    if 'MATCH' in o: return (0,lab,f,'MATCH')
    L=[];Rr=[];NL=[0,0]
    for l in o.splitlines():
        if ' | ' not in l: continue
        x,y=l[2:].split(' | ',1)
        g=lambda s:re.sub(r'\s*(#|<).*','',s.strip()[9:]) if len(s.strip())>9 else ''
        h=lambda s:re.sub(r'\b(b\w*[+-]?( cr\d,)?|bl) .*',r'\1',s)
        x,y=h(g(x)),h(g(y))
        x,y=[re.sub(r'(addi r\d+,r\d+),(-281\d\d|0)$',r'\1,TL',v) for v in (x,y)]
        no=('nop','ld r2,40(r1)')
        x=re.sub(r'\(r2\).*','(r2)',re.sub(r'-?\w+\(r2\)','X(r2)',x)); y=re.sub(r'-?\w+\(r2\)','X(r2)',y)
        x,y=[re.sub(r'^addis (r\d+),r13,0$',r'lwz \1,X(r2)',re.sub(r'^addi (r\d+),(r\d+),TL$',r'add \1,\2,r13',v)) for v in (x,y)]
        if x=='nop': NL[0]+=1
        if y=='nop': NL[1]+=1
        if x and x not in no: L.append(x)
        if y and y not in no: Rr.append(y)
    if not L: return (999,lab,f,o[:200])
    m=difflib.SequenceMatcher(None,L,Rr,False); same=sum(b.size for b in m.get_matching_blocks())
    sc=len(L)+len(Rr)-2*same
    return (sc or 0.5+abs(NL[0]-NL[1])/10,lab,f,f'nops {NL}')
def sweep(addr,items,top=6):
    with ThreadPoolExecutor(4) as p: r=sorted(p.map(one,[(addr,i,l,s) for i,(l,s) in enumerate(items)]),key=lambda x:x[0])
    for x in r[:top]: print(x)
    if r[0][3]=='MATCH':
        s=open(r[0][2]).read(); print('MATCH',r[0][1])
    return r

def show(addr,f,n=24):
    t=subprocess.run(['python3','tools/try.py',f,'-d']+FLAGS,capture_output=True,text=True).stdout
    t=blk(t,addr)
    A=[[],[]]
    for l in t.splitlines():
        if ' | ' not in l: continue
        for k,s in enumerate(l[2:].split(' | ',1)):
            s=s.strip()[9:]
            s=re.sub(r'\s*(#|<).*','',s); s=re.sub(r'\b(b\w*[+-]?( cr\d,)?|bl) .*',r'\1',s); s=re.sub(r'-?\w+\(r2\)','X(r2)',s); s=re.sub(r'(addi r\d+,r\d+),(-281\d\d|0)$',r'\1,TL',s)
            s=re.sub(r'^addis (r\d+),r13,0$',r'lwz \1,X(r2)',re.sub(r'^addi (r\d+),(r\d+),TL$',r'add \1,\2,r13',s))
            if s and s not in ('nop','ld r2,40(r1)'): A[k].append(s)
    d=[x for x in difflib.unified_diff(A[0],A[1],lineterm='',n=1) if x[:3] not in ('---','+++')]
    print('\n'.join(d[:n]))

import shutil,random
OK=os.environ['S']+'/dtok/'
_sw=sweep
HK=['-O3','-fno-strict-aliasing','-fno-exceptions']
def keep(f,addr):
    d=OK if not FLAGS else os.environ['S']+'/hkok/'
    os.makedirs(d,exist_ok=True); shutil.copy(f,d+addr+'.cpp')
def flags(l):
    FLAGS[:]=l
def sweep(addr,items,top=6):
    r=_sw(addr,items,top)
    if r and r[0][0]==0: keep(r[0][2],addr)
    return r
def climb(addr,mk,stm,rounds=40,batch=24,seed=1):
    """order of statements: moves and swaps, keeping the best"""
    rng=random.Random(seed); cur=list(stm); seen={tuple(cur)}
    with ThreadPoolExecutor(4) as p:
        c=one((addr,'c',0,mk(cur)))[0]; pool=[(c,cur)]
        for r in range(rounds):
            if c==0: break
            B=[]
            for _ in range(batch*6):
                if len(B)>=batch: break
                x=list(rng.choice(pool[:4])[1])
                for _ in range(rng.choice((1,1,2,3))):
                    i=rng.randrange(len(x)); 
                    if rng.random()<.6: k=rng.choice((1,1,1,2,3)); b=x[i:i+k]; del x[i:i+k]; j=rng.randrange(len(x)+1); x[j:j]=b
                    else: j=rng.randrange(len(x)); x[i],x[j]=x[j],x[i]
                if tuple(x) in seen: continue
                seen.add(tuple(x)); B.append(x)
            for q,x in zip(p.map(one,[(addr,f'c{i}',i,mk(x)) for i,x in enumerate(B)]),B): pool.append((q[0],x))
            pool.sort(key=lambda t:t[0]); pool=pool[:12]; c=pool[0][0]
    open(f'build/try/sw/{addr}_best.cpp','w').write(EX+mk(pool[0][1]))
    print(addr,'climb',c,' '.join(pool[0][1])[:300])
    if c==0: keep(f'build/try/sw/{addr}_best.cpp',addr)
    return c
import itertools
def nest(steps,ret='return;'):
    """steps: plain statements, or ('?',cond); every condition nested or an early return.
    ('||',c1,c2) also joined. Yields (label, body)."""
    k=[i for i,s in enumerate(steps) if isinstance(s,tuple)]
    for m in itertools.product('nr',repeat=len(k)):
        o='';e='';j=0
        for s in steps:
            if not isinstance(s,tuple): o+=s+' '; continue
            c=' && '.join(f'({x})' for x in s[1:]) if len(s)>2 else s[1]
            nc=' || '.join(f'!({x})' for x in s[1:])
            if m[j]=='n': o+=f'if ({c}) {{ '; e+='} '
            else: o+=f'if ({nc}) {ret} '
            j+=1
        yield ''.join(m),o+e
