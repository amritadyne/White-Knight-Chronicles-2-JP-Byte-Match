# garr.py: a pointer that walks a table (vA = base; for (i..; i++, vA += K) .. FIELD(T, vA + off, 0)) written as an indexed array of structs
import re
from tailm import split
SZ={'u8':1,'s8':1,'char':1,'bool':1,'u16':2,'s16':2,'short':2,'u32':4,'int':4,'s32':4,'float':4,'u64':8,'s64':8}
def one(s,p,k,idxmode):
    pre,b,post,decl=split(s)
    m=re.search(r'\b%s = (?:\((?:u32|int|char\*|void\*)\))?\(?([^;]*?)\)?; '%p,b)
    if not m: return None
    base=m[1]; 
    f=re.compile(r'for \((\w+) = ([^;]*); ([^;]*); ([^)]*)\) \{').search(b,m.end())
    if not f: return None
    st=f[4]; q=re.search(r',? ?\b%s \+= (\d+)'%p,st)
    if q: K=int(q[1]); st2=st.replace(q[0],'').lstrip(', '); body0=b[f.end():]
    else:
        g=re.search(r'\b%s = (?:\(\w+\*?\))?\(?(?:\(char\*\))?%s \+ (\d+)\)?; ?'%(p,p),b[f.end():])
        if not g: return None
        K=int(g[1]); st2=st; body0=b[f.end():].replace(g[0],'',1)
    iv=f[1]
    if K<2: return None
    # offset inside the base
    off0=0; o=re.match(r'\(?&(g_\w+)\.f_([0-9a-f]+)\)?$',base) or re.match(r'\(?\(?&\(?&(g_\w+)\)?->f_([0-9a-f]+)\)?\)?$',base)
    glob=None
    if o: glob=o[1]; off0=int(o[2],16)
    else:
        o=re.match(r'\(?&(g_\w+)\)?$',base)
        if o: glob=o[1]
    F={}
    def rep(z):
        t=z[1]; of=int(z[2] or 0)+int(z[3]); F[of]=t; return '\x01%d\x02'%of
    x=re.sub(r'\bF(?:IELD|LD)\((\w+), (?:\(char\*\))?%s(?: \+ (-?\d+))?, (-?\d+)\)'%p,rep,body0)
    if re.search(r'\b%s\b'%p,x) or not F: return None
    lo=min(F)+off0 if glob else min(F); d0=0 if glob else 0
    if glob:
        G={of+off0:t for of,t in F.items()}
        sh=off0
        if min(G)<0: return None
        if max(G)>=K: return None
    else:
        if min(F)<0: 
            d0=-min(F); d0=(d0+7)//8*8 if d0%8 and K%8==0 else d0
        G={of+d0:t for of,t in F.items()}; sh=d0
        if max(G)>=K: return None
    pos=0;fs=''
    for of in sorted(G):
        t=G[of]
        if t not in SZ or of%SZ[t] or of<pos: return None
        if of>pos: fs+='char p%d[%d]; '%(pos,of-pos)
        fs+='%s a%d; '%(t,of); pos=of+SZ[t]
    if pos<K: fs+='char p%d[%d]; '%(pos,K-pos)
    al=''
    n=re.sub(r'\W','',p); dcl='struct ga_%s { %s}%s;'%(n,fs,al)
    if glob: b0='((ga_%s*)&%s)'%(n,glob)
    elif d0: b0='((ga_%s*)((char*)(%s) - %d))'%(n,base,d0)
    else: b0='((ga_%s*)(%s))'%(n,base)
    if idxmode==0: acc=lambda of:'%s[%s].a%d'%(b0,iv,of)
    elif idxmode==1: acc=lambda of:'(%s + %s)->a%d'%(b0,iv,of)
    else: acc=lambda of:'e_->a%d'%of
    x=re.sub('\x01(-?\\d+)\x02',lambda z:acc(int(z[1])+sh),x)
    if idxmode==2: x=' ga_%s* e_ = &%s[%s];'%(n,b0,iv)+x
    hd='for (%s = %s; %s; %s) {'%(iv,f[2],f[3],st2)
    nb=b[:m.start()]+(b[m.end():f.start()])+hd+x
    pre2=pre
    if glob and idxmode<2:
        r=re.search(r'extern (\w+) %s;'%glob,pre)
        if r and len(re.findall(r'\b%s\b'%glob,pre+nb.replace('&'+glob,'')))==1:
            pre2=pre.replace(r[0],'%s extern ga_%s %s[];'%(dcl,n,glob)); nb=nb.replace('((ga_%s*)&%s)'%(n,glob),glob); dcl=''
    y=pre2+nb+post
    if dcl: u=y.index('#include "wkc2.h"')+len('#include "wkc2.h"')+1; y=y[:u]+dcl+'\n'+y[u:]
    return y
def forms(s):
    R=[]; P=list(dict.fromkeys(re.findall(r'\b([tv]\d+) \+= \d+',s)+re.findall(r'\b([tv]\d+) = (?:\(\w+\*?\))?\(?(?:\(char\*\))?\1 \+ \d+\)?;',s)))
    P=[p if isinstance(p,str) else p for p in P]
    for k in range(3):
        for p in P[:6]:
            t=one(s,p,k,k)
            if t: R.append(('ga%d_%s'%(k,p),t))
        if len(P)>1:
            t=s;c=0
            for p in P:
                u=one(t,p,k,k)
                if u: t=u;c+=1
            if c>1: R.append(('ga%dall'%k,t))
    return R
