import sys,os,struct,re,pickle; sys.path.insert(0,'tools')
from multiprocessing import Pool
from beam import *
import lift as L
R_=R
o=Original();F=load_functions();AR=L.arity_finder(o,F)
PAT=re.compile(r'(?m)^    if \(((?:!\()?.*)\) \{\n +(v\d+|\w+) = (?:\(\w+\))?\(?([01])\)?;\n    \} else \{\n +\2 = (?:\(\w+\))?\(?([01])\)?;\n    \}\n')
def shapes(d,c):
    """The function's 0/1 choice as an early-returning inline, or as the whole function."""
    m=PAT.search(c); out=[]
    if not m or m[3]==m[4]: return out
    h=re.match(r'\s*(?:static )?([\w ]+?\**) ?(fn_[0-9a-f]{8})\((.*?)\) \{\n',c)
    if not h: return out
    before=c[h.end():m.start()]; after=c[m.end():]; v=m[2]
    cond,x,y=m[1],m[3],m[4]
    decl=re.sub(rf'(?m)^    \w+ {v};\n','',before)
    tail=after.strip()
    vs=[f'    if ({cond}) return {x};\n    return {y};\n']
    if cond.startswith('!(') : vs.append(f'    if ({cond[2:-1]}) return {y};\n    return {x};\n')
    else: vs.append(f'    if (!({cond})) return {y};\n    return {x};\n')
    whole=re.fullmatch(rf'return \(\w+\)\({v}\);\n\}}',tail)
    names=[p.split()[-1].strip('*&') for p in h[3].split(',') if p.strip() and p.strip()!='void'] if h[3].strip() else []
    if re.search(r'\(',h[3]): return out
    for i,b in enumerate(vs):
        if whole:
            for t in ('bool','int'): out.append((f'w{i}{t}',(d,c[:h.start()]+f'{t} {h[2]}({h[3]}) {{\n{decl}{b}}}')))
        elif re.match(rf'return .*\b{v}\b.*;\n\}}$',tail) and tail.count(v)==1:
            t0=re.sub(rf'\b{v}\b',f'test_({", ".join(names)})',tail)
            for t in ('bool','int'):
                for rt in dict.fromkeys((h[1],'bool','u32')): out.append((f'h{i}{t}{rt}',(d,f'static inline {t} test_({h[3]}) {{\n{decl}{b}}}\n{rt} {h[2]}({h[3]}) {{\n    {t0}')))
    return out
def job(a):
    n=F[a]
    try: r=L.lift(a,struct.unpack('>%dI'%(n//4),o.read(a,n//4*4)),AR)
    except Exception: return a,[]
    if r is None: return a,[]
    return a,[(k,L.file_text([],r[2],[(a,q[0],q[1])]),q+(r[2],)) for k,q in shapes(r[0],r[1])]
if __name__=='__main__':
    M=set(int(x,16) for x in re.findall(r'(?m)^([0-9a-f]{8}).*MATCH',open('/home/user/land/build/check_32508.log').read()))
    A=[a for a,n in F.items() if a not in M and n<=1500]
    with Pool(int(os.environ.get('WKC2_JOBS','3'))) as p: V=p.map(job,A,chunksize=16)
    todo=[(a,)+x for a,v in V for x in v]; print(len(A),len({t[0] for t in todo}),len(todo),flush=True)
    res={}; ex={}
    for i in range(0,len(todo),240):
        part={str(j):t for j,t in enumerate(todo[i:i+240])}
        r=compile_texts({j:t[2] for j,t in part.items()},{j:P.flags_at(t[0]) for j,t in part.items()})
        for j,(a,k,x,q) in part.items():
            b=r.get(j)
            if b is None or isinstance(b,str): res[a,k]=(9e8,x,(b or '')[:200]); continue
            ob=Object(b)
            for n,sec,st,sz in ob.functions():
                if n==f'.fn_{a:08x}':
                    s=R_.score(ob.section_bytes(sec)[st:st+sz],o.read(a,F[a]),reloc_masks(ob,sec,st,sz)); v=0 if s[2] else s[0]; res[a,k]=(v,x,'')
                    if v==0: ex.setdefault(a,q)
    pickle.dump(res,open(os.environ['S']+'/boolh.res','wb')); pickle.dump(ex,open(os.environ['S']+'/boolh.pkl','wb'))
    best={}
    for (a,k),(v,x,e) in res.items(): best[a]=min(best.get(a,(9e9,'')),(v,k))
    print('exact',len(ex),' '.join('%08x'%a for a in sorted(ex))); print(' '.join('%08x:%d:%s'%(a,v,k) for a,(v,k) in sorted(best.items(),key=lambda z:z[1])[:60] if v))
