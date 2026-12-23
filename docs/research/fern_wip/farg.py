"""callees reached by a call whose lifted text passes a float the callee never reads"""
import sys,os,struct,re,pickle; sys.path.insert(0,'tools')
from multiprocessing import Pool
from beam import *
import lift as L
R_=R
o=Original();F=load_functions();AR=L.arity_finder(o,F)
C={}
def reads(a,depth=0):
    """FPR arguments a callee may read before writing (address order; calls and tail calls followed)."""
    if a in C: return C[a]
    n=F.get(a)
    if not n: return None
    C[a]=set(range(1,14)) if depth else None
    w=struct.unpack('>%dI'%(n//4),o.read(a,n//4*4)); wr=set(); rd=set()
    for i,x in enumerate(w):
        op=x>>26
        if op==18:
            t=(x&0x3fffffc); t=t-0x4000000 if t&0x2000000 else t; t=a+4*i+t
            if x&1 or not a<=t<a+n:
                if t in F and depth<4: s=reads(t,depth+1)
                else: s=set(range(1,14))
                rd|=(s if s is not None else set(range(1,14)))-wr
                if x&1: wr|=set(range(0,14))
            continue
        if op==19 and x&1 and (x>>1&0x3ff)==528: rd|=set(range(1,14))-wr; wr|=set(range(14)); continue
        u=L.float_use(x); rd|=u[0]-wr; wr|=u[1]
    C[a]=rd&set(range(1,14)); return C[a]
def shapes(d,c,calls):
    out=[]; code=c; k2=dict(calls); hit=0
    for key,(rt,types,*rest) in calls.items():
        ad=key if isinstance(key,int) else key[0]
        if not isinstance(ad,int) or ad not in F: continue
        fl=[i for i,t in enumerate(types) if t in('float','double')]
        if not fl: continue
        s=reads(ad)
        if s is None: continue
        dr=[i for j,i in enumerate(fl) if j+1 not in s]
        # only trailing ones can be dropped without renumbering
        while dr and dr!=fl[len(fl)-len(dr):]: dr=dr[1:]
        if not dr: continue
        name=L.callee_name(key,rest[0]); sp=L._call_spans(code,name)
        if not sp or any(len(x)!=len(types) for _,_,x in sp): continue
        for b,e,x in reversed(sp): code=code[:b]+f'{name}({", ".join(y for j,y in enumerate(x) if j not in dr)})'+code[e:]
        k2[key]=(rt,[t for j,t in enumerate(types) if j not in dr],*rest); hit=1
    return [('fa',(d,code,k2))] if hit else []
def job(a):
    n=F[a]
    try: r=L.lift(a,struct.unpack('>%dI'%(n//4),o.read(a,n//4*4)),AR)
    except Exception: return a,[]
    if r is None: return a,[]
    try: return a,[(k,L.file_text([],q[2],[(a,q[0],q[1])]),q) for k,q in [('base',r)]*0+shapes(*r)]
    except Exception as e: return a,[('err',repr(e),None)]
if __name__=='__main__':
    M=set(int(x,16) for x in re.findall(r'(?m)^([0-9a-f]{8}).*MATCH',open('/home/user/land/build/check.log').read()))
    A=[a for a,n in F.items() if a not in M and n<=3000]
    with Pool(int(os.environ.get('WKC2_JOBS','3'))) as p: V=p.map(job,A,chunksize=16)
    er=[x[1] for a,v in V for x in v if x[0]=='err']; print('err',len(er),er[:2])
    todo=[(a,)+x for a,v in V for x in v if x[0]!='err']; print(len(A),len(todo),flush=True)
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
    pickle.dump(res,open(os.environ['S']+'/farg.res','wb')); pickle.dump(ex,open(os.environ['S']+'/farg.pkl','wb'))
    print('exact',len(ex),' '.join('%08x'%a for a in sorted(ex))); print(' '.join('%08x:%d'%(a,v[0]) for (a,k),v in sorted(res.items(),key=lambda z:z[1][0])[:60] if v[0]))
