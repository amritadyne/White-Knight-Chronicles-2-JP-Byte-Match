"""callees reached by a call whose lifted text passes a float the callee never reads"""
import sys,os,struct,re,pickle; sys.path.insert(0,'tools')
from multiprocessing import Pool
from beam import *
import lift as L
R_=R
o=Original();F=load_functions();AR=L.arity_finder(o,F)

FLD=re.compile(r'^ +(.+?) (f_([0-9a-f]+))((?:\[\d+\])*);$')
SZ={'u8':1,'s8':1,'char':1,'bool':1,'u16':2,'s16':2,'short':2,'u32':4,'int':4,'s32':4,'float':4,'u64':8,'s64':8,'double':8,'vec':16,'vf4':16,'vector float':16}
BV=lambda v: re.compile(r'\(u64\)\('+v+r'\.f_0\), \(u64\)\(\(\(unsigned long long\)\(0\) & 0xffffffffULL\) \| \(\(\(unsigned long long\)\('+v+r'\.f_8\) << 32\) & 0xffffffff00000000ULL\)\)')
def twelve(q,inline):
    """12-byte objects passed on by value; inline: made in the argument itself."""
    d,t,ks=q; hit=0; d=list(d)
    for v in sorted(set(re.findall(r'\b(r[0-9a-f]+_)\.f_0\b',t))):
        while True:
            m=BV(v).search(t)
            if not m: break
            names={L.callee_name(key,x[2]):key for key,x in ks.items()}
            for nm in names:
                for b,e,a in L._call_spans(t,nm):
                    if b<=m.start()<e:
                        i=next((i for i,x in enumerate(a) if re.fullmatch(r'\(u64\)\('+v+r'\.f_0\)',x.strip())),None)
                        if i is not None: g=(nm,i)
            nm,i=g; key=names[nm]; rt,ty,lo=ks[key]; ty=list(ty)
            if ty[i:i+2]==['u64','u64']: ks[key]=(rt,ty[:i]+['bv_ret_s12']+ty[i+2:],lo)
            elif ty[i]!='bv_ret_s12': return None
            t=t[:m.start()]+v+t[m.end():]; hit=1
        k=re.search(r'(?m)^ +(bv_\w+) '+v+' = ((?:fn|stub)_\w+)\(',t) or re.search(r'(?m)^ +(bv_\w+) '+v+'()\;',t)
        if not k or not hit: continue
        old=k[1]
        if old!='bv_ret_s12':
            d=[x for x in d if not x.startswith(f'struct {old} ')]
            for kk,x in list(ks.items()):
                if x[0]==old: ks[kk]=('bv_ret_s12',)+tuple(x[1:])
            t=re.sub(r'\b'+old+r'\b','bv_ret_s12',t)
    if not hit: return None
    if inline:
        for m in list(re.finditer(r'(?m)^ +bv_ret_s12 (r[0-9a-f]+_) = (.*);\n',t))[::-1]:
            rest=t[m.end():]; u=[x for x in re.finditer(r'\b'+m[1]+r'\b',rest)]
            nx=re.search(r'(?m)^ +bv_ret_s12 '+m[1]+' = ',rest); u=[x for x in u if not nx or x.start()<nx.start()]
            if len(u)!=1: continue
            t=t[:m.start()]+rest[:u[0].start()]+m[2]+rest[u[0].end():]
    return ['struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };']+d,t,ks
def shapes(d,c,calls):
    m=re.search(r'(?m)^ +(unk_[0-9a-f]{8}_l) l;$',c)
    if not m: return []
    tag=m[1]; k=[i for i,x in enumerate(d) if x.startswith(f'struct {tag} {{')]
    if len(k)!=1: return []
    dl=d[k[0]]; mem=[]; pos=0
    for l in dl.split('\n')[1:]:
        p=re.fullmatch(r' +char pad_([0-9a-f]+)\[(\d+)\];',l)
        if p: pos=int(p[1],16)+int(p[2]); continue
        f=FLD.match(l)
        if f:
            if f[4]: return []
            s=4 if '*' in f[1] else SZ.get(f[1])
            if not s: return []
            mem.append((int(f[3],16),f[1],s)); pos=int(f[3],16)+s
        elif not l.startswith('}'): return []
    end=pos
    ptr=re.compile(r'\(&l(?:\.f_([0-9a-f]+))?\)(?!->)')
    at=sorted({int(x[1] or '0',16) for x in ptr.finditer(c)})
    CALL=re.compile(r'(?m)^( +)((?:fn|stub)_([0-9a-f]{8})(?:_\d+)?)\((\(void\*\)\(\(&l(?:\.f_([0-9a-f]+))?\)\))(?:, )?(.*)\);$')
    cs=[x for x in CALL.finditer(c)]
    names={L.callee_name(key,v[2]):key for key,v in calls.items()}
    good=[]
    for x in cs:
        key=names.get(x[2])
        if key is None or calls[key][0]!='void' or calls[key][1][:1]!=['void*']: continue
        n=len(re.findall(r'\b'+x[2]+r'\(',c)); 
        if n!=sum(1 for y in cs if y[2]==x[2]): continue
        good.append((x,key,int(x[5] or '0',16)))
    if not good: return []
    out=[]
    offs=sorted({n for _,_,n in good})
    def build(sel,mode,copy=0):
        t=c; ks=dict(calls); types={}
        # the size: a callee used for two objects has one type, the larger
        ext={n:min([q for q in at if q>n]+[end]) for n in sel}
        by={}
        for x,key,n in good:
            if n in sel: by.setdefault(key,[]).append(n)
        for key,ns in by.items():
            if any(n not in sel for x,k2,n in good if k2==key): return None
        typ={}
        for key,ns in by.items():
            n=max(ns,key=lambda q:ext[q]-q); typ[key]=n
        T={}   # object offset -> type tag; objects set by two callees need one type
        for x,key,n in good:
            if n in sel:
                T.setdefault(n,typ[key])
                if T[n]!=typ[key]: return None
        decl=[]
        for n in sorted(set(T.values())):
            ms=[]; pos=n; e=ext[n]
            shape={}
            for q,tt in T.items():
                if tt==n:
                    for a,ty,s in mem:
                        if q<=a<ext[q]: shape.setdefault(a-q,(ty,s))
            pos=0; ls=[]
            for a in sorted(shape):
                ty,s=shape[a]
                if a<pos: return None
                if a>pos: ls.append(f'    char pad_{pos:x}[{a-pos}];')
                b=re.sub(r'^(unk_\w+)',r'struct \1',ty); b={'vec':'vector float'}.get(b,b)
                ls.append(f'    {b} f_{a:x};'); pos=a+s
            if e-n>pos: ls.append(f'    char pad_{pos:x}[{e-n-pos}];'); pos=e-n
            if pos<=0: return None
            if pos%4 or mode=='x': ls.append(f'    char pad_{pos:x}[{4-pos%4}];')
            decl.append(f'struct bv_{A_:08x}_{n:x} {{\n'+'\n'.join(ls)+'\n};')
        for x,key,n in good:
            if n not in sel: continue
            tg=f'bv_{A_:08x}_{T[n]:x}'
            pre=f'{tg} ' if mode!='a' else ''
            t=t.replace(x[0],f'{x[1]}{pre}r{n:x}_ = {x[2]}({x[6]});',1)
            rt,ty,lo=calls[key]; ks[key]=(tg,ty[1:],lo)
        def ren(z):
            a=int(z[1],16)
            for n in sel:
                if n<=a<ext[n]: return f'r{n:x}_.f_{a-n:x}'
            return z[0]
        t=re.sub(r'\(&l\)->f_([0-9a-f]+)\b',ren,t); t=re.sub(r'\bl\.f_([0-9a-f]+)\b',ren,t)
        if 0 in sel: t=re.sub(r'\(&l\)(?!->)','(&r0_)',t)
        for n in sel:
            if n: t=t.replace(f'(&r{n:x}_.f_0)',f'(&r{n:x}_)')
        ln=f'    {tag} l;\n'
        dd=list(d)
        if not re.search(r'\bl\b(?!\.f_[0-9a-f]+x)',t.replace(ln,'')): t=t.replace(ln,'@@'); 
        else: t=t.replace(ln,ln+'@@')
        t=t.replace('@@',''.join(f'    bv_{A_:08x}_{T[n]:x} r{n:x}_;\n' for n in sorted(sel)) if mode=='a' else '',1)
        return (dd+decl,t,ks)
    seen=set()
    sets=[offs]+([[n] for n in offs] if len(offs)>1 else [])
    for s in sets[:6]:
        for mode in 'ia':
            q=build(s,mode)
            if not q: continue
            Q=[('',q)]
            for il in ((0,1) if mode=='i' else (0,)):
                z=twelve((q[0],q[1],dict(q[2])),il)
                if z: Q.append(('sn'[il],z))
            if len(Q)>1: Q=Q[1:]
            for w,q in Q:
                if q[1] not in seen: seen.add(q[1]); out.append((f'{len(s)}{s[0]:x}{mode}{w}',q))
    return out
def job(a):
    global A_; A_=a
    n=F[a]
    try: r=L.lift(a,struct.unpack('>%dI'%(n//4),o.read(a,n//4*4)),AR)
    except Exception: return a,[]
    if r is None: return a,[]
    try: return a,[(k,L.file_text([],q[2],[(a,q[0],q[1])]),q) for k,q in [('base',r)]*0+shapes(*r)]
    except Exception as e: return a,[('err','%08x '%a+repr(e),None)]
if __name__=='__main__':
    M=set(int(x,16) for x in re.findall(r'(?m)^([0-9a-f]{8}).*MATCH',open('/home/user/land/build/check_base28.log').read()))
    A=[int(x,16) for x in sys.argv[1:]] or [a for a,n in F.items() if a not in M and n<=3000]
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
    pickle.dump(res,open(os.environ['S']+'/sval2.res','wb')); pickle.dump(ex,open(os.environ['S']+'/sval2.pkl','wb'))
    BE=[(k,v) for k,v in res.items() if v[0]>=9e8]; print('failed',len(BE),*[('%08x'%k[0],k[1],re.findall('error: .*',v[2])[:1]) for k,v in BE[::max(1,len(BE)//6)]])
    print('exact',len(ex),' '.join('%08x'%a for a in sorted(ex))); print(' '.join('%08x:%d'%(a,v[0]) for (a,k),v in sorted(res.items(),key=lambda z:z[1][0])[:60] if v[0]))
