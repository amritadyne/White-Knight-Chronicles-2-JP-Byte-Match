import struct,sys,itertools,pickle,os
from h69 import *
from common import *
o=Original();FN=load_functions(); M={int(l[:8],16) for l in open('/home/user/land/build/check_base28.log') if ' MATCH' in l}
def parse(a):
    n=FN[a]; w=struct.unpack('>%dI'%(n//4),o.read(a,n//4*4)); checks=[]; i=0; call=None
    last=None
    for i,x in enumerate(w):
        op=x>>26; rt=x>>21&31; ra=x>>16&31; d=x&0xffff
        if op in (32,34,40) and ra in (3,31): last=(op,d,rt)
        elif op==11:
            if ra==4 and d==0: checks.append(('key',0,0))
            elif last and ra==last[2] and d==0 and call is None: checks.append(({32:'w',34:'b',40:'h'}[op_ if (op_:=last[0]) else 0],last[1],0)); last=None
        elif op==18 and x&1:
            t=x&0x3fffffc; t=t-0x4000000 if t&0x2000000 else t
            if a+4*i+t!=0x37a360 or call is not None: return None
            call=i
    if call is None: return None
    # after the call
    R={}; no=lo=None; half=None; sh=False; key=None
    for j in range(call+1,len(w)):
        x=w[j]; op=x>>26; rt=x>>21&31; ra=x>>16&31; rb=x>>11&31; d=x&0xffff; xo=x>>1&0x3ff
        if op==32 and ra==31 and no is None: no=d; continue
        if op==32 and ra==31 and half is not None and lo is None: lo=d; R[rt]=0; continue
        if op==31 and xo==824 and half is None: half=ra; R[ra]=1; sh=True; continue
        if half is None: continue
        if op==31 and xo==202: sh=False; R[ra if 0 else rt]=R.get(ra,1); continue
        if op==14 and ra==0: R[rt]=0; continue
        if op==7: R[rt]=R.get(ra,0)*d; continue
        if op==21:
            s=x>>11&31; R[ra]=R.get(rt,0)<<s; continue
        if op==31 and xo==444: R[ra]=R.get(rt,0); continue
        if op==31 and xo==266: R[rt]=R.get(ra,0)+R.get(rb,0); continue
        if op==31 and xo==40: R[rt]=R.get(rb,0)-R.get(ra,0); continue
        if op==30: R[ra]=R.get(rt,0); continue
        if op==14 : R[rt]=R.get(ra,0); continue
        if op==32: key=d; stride=R.get(ra); break
        return None
    if key is None or lo is None or not stride: return None
    return checks,no,lo,stride,key,sh
CORES=['int m = 0; int lo = 0; int hi = a->N - 1; while (lo <= hi) { int d = (hi - lo + 1) H; m = lo + d; I& e = a->L[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;',
'int lo = 0; int hi = a->N - 1; int m = 0; while (lo <= hi) { int d = (hi - lo + 1) H; m = lo + d; I& e = a->L[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;',
'int m = 0; int hi = a->N - 1; int lo = 0; while (lo <= hi) { int d = (hi - lo + 1) H; m = lo + d; I& e = a->L[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;',
'int lo = 0; int hi = a->N - 1; while (lo <= hi) { int m = lo + (hi - lo + 1) H; I* e = &a->L[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;',
'int lo = 0; int hi = a->N - 1; while (lo <= hi) { int m = lo + (hi - lo + 1) H; I* e = &a->L[m]; if (key == e->key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0;',
'int lo = 0; int hi = a->N - 1; while (lo <= hi) { int m = lo + (hi - lo + 1) H; I* e = &a->L[m]; if (key == e->key) return e; else if (key >= e->key) lo = m + 1; else hi = m - 1; } return 0;',
'int m = 0; int lo = 0; int hi = a->N - 1; while (lo <= hi) { int d = (hi - lo + 1) H; m = lo + d; I& e = a->L[(u32)m]; if (key == e.key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0;',
'int m = 0; int lo = 0; int hi = a->N - 1; while (lo <= hi) { int d = (hi - lo + 1) H; m = lo + d; I& e = a->L[(u32)m]; if (key == e.key) return &e; else if (key >= e.key) lo = ++m; else hi = --m; } return 0;',
'int m = 0; int lo = 0; int hi = a->N - 1; while (lo <= hi) { int d = (hi - lo + 1) H; m = lo + d; I& e = a->L[(u32)m]; if (e.key == key) return &e; if (key < e.key) hi = --m; else lo = ++m; } return 0;']
def source(a,p,ci,bt,ord_=0):
    checks,no,lo,stride,key,sh=p
    F={}
    for k,off,_ in checks:
        if k!='key': F[off]=k
    res=[c for c in checks if c[0]=='w' and c[1] not in (no,lo)]
    if len(res)!=1: return None
    F.setdefault(no,'w'); F.setdefault(lo,'w'); nm={no:'count',lo:'list',res[0][1]:'data'}; ty={'count':'int','list':'I*','data':'Q*'}
    pos=0; s=[]
    for off in sorted(F):
        if off>pos: s.append(f'    char pad_{pos:x}[{off-pos}];')
        t=ty[nm[off]]+' '+nm[off] if off in nm else {'b':bt,'h':'u16','w':'u32'}[F[off]]+f' f_{off:x}'
        nm.setdefault(off,f'f_{off:x}'); s.append(f'    {t};'); pos=off+{'b':1,'h':2,'w':4}[F[off]]
    g=''.join(f'    if (!{"key" if k=="key" else "a->"+nm[off]}) {{\n        return 0;\n    }}\n' for k,off,_ in checks)
    core=CORES[ci].replace('a->N','a->count').replace('a->L','a->list').replace(') H',') >> 1' if sh else ') / 2')
    it=(f'    char pad_0[{key}];\n' if key else '')+'    u32 key;\n'+(f'    char pad_{key+4:x}[{stride-key-4}];\n' if stride>key+4 else '')
    if stride%4: return None
    return '#include "wkc2.h"\n\nstruct Q;\nstruct I {\n'+it+'};\nstruct A {\n'+'\n'.join(s)+'\n};\nextern "C" {\nbool fn_0037a360(Q*);\n'+f'I* fn_{a:08x}(A* a, u32 key) {{\n'+g+'    if (!fn_0037a360(a->data)) {\n        return 0;\n    }\n    '+core+'\n}\n}\n'
if __name__=='__main__':
    P={a:p for a,n in FN.items() if a not in M and n<=400 for p in [parse(a)] if p}
    print(len(P)); T={}; own={}
    for a,p in P.items():
        for ci in range(len(CORES)):
            for bt in ('bool','u8'):
                t=source(a,p,ci,bt)
                if t: k=f'{a:08x}_{ci}{bt[0]}'; T[k]=t; own[k]=a
    import beam
    beam._W.update({'orig':o,'functions':FN})
    from beam import compile_texts,P as PP
    r=compile_texts(T,{k:PP.flags_at(own[k]) for k in T}); B={}; SRC={}
    for k,x in r.items():
        s=beam._score((k,x,own[k]))[1] if not isinstance(x,str) else (9e9,False,0)
        if s is None: continue
        v=0 if s[1] else s[0]
        if v<B.get(own[k],(9e10,))[0]: B[own[k]]=(v,k[9:]); SRC[own[k]]=T[k]
    pickle.dump({a:SRC[a] for a in B if B[a][0]==0},open(os.environ['S']+'/bs_exact.pkl','wb'))
    print('exact',sum(v[0]==0 for v in B.values())); print(*[f'{a:08x}:{FN[a]}:{v[0]}:{v[1]}:{P[a][3:]}' for a,v in sorted(B.items(),key=lambda z:z[1]) if v[0]][:40]); print('no source',[f'{a:08x}' for a in P if a not in B][:10])
