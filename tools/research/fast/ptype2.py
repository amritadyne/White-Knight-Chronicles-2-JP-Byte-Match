# ptype2.py ADDR...: like ptype.py, but the original function becomes an always_inline helper behind a wrapper whose parameters (this included) take other types
import os,re,sys; S=os.environ['S']; os.environ.setdefault('FL','-O3 -fno-strict-aliasing -fno-exceptions')
import bat; from ptype import split,sym
I={'int':['u32','s64'],'u32':['int','u64'],'unsigned':['int','u64']}
def parts(s):
    e=s.rindex('// as'); as_=s[e:].split()[2]; t=s[:e].rstrip()
    # last top-level function: match braces from the end
    d=0; o=None; q=None; k=len(t)-1
    st=[]; inq=None; tops=[]; 
    i=0; n=len(t); depth=0; last=0
    while i<n:
        c=t[i]
        if inq:
            if c=='\\': i+=1
            elif c==inq: inq=None
        elif c in '"\'': inq=c
        elif c=='#' and (i==0 or t[i-1]=='\n'):
            while i<n and t[i]!='\n': i+=2 if t[i]=='\\' else 1
            if depth==0: last=i+1
        elif c=='/' and t[i:i+2]=='//':
            while i<n and t[i]!='\n': i+=1
            if depth==0: last=i+1
        elif c=='{':
            if depth==0: st=(last,i)
            depth+=1
        elif c=='}':
            depth-=1
            if depth==0: tops.append((st[0],st[1],i+1)); last=i+1
        elif c==';' and depth==0: last=i+1
        i+=1
    a,b,z=tops[-1]; 
    # function with initialiser list: header up to the first ')' closing the parameters
    h=t[a:b]; h0=len(h)-len(h.lstrip()); a+=h0; h=h[h0:]; pr=t[:a]; bd=t[a:z]
    m=re.match(r'([^(){}]*?)((?:\w+::)*(?:operator\s*[^\s(]+|~?\w+))\(',h)
    if not m or 'fw_' in h: return
    i=m.end();d=1
    while d: d+={'(':1,')':-1}.get(h[i],0); i+=1
    old=h[m.end():i-1]; P=split(old); rest=bd[i:]; q=rest[:rest.find('{')].strip()
    cls,_,sh=m[2].rpartition('::'); ret=m[1].strip(); kind=''
    if cls:
        c1=cls.split('::')[-1]
        if sh==c1: kind='C'
        elif sh=='~'+c1: kind=re.search(r'D[012]Ev',as_)[0][:2]
        f=[x for x in re.finditer(r'struct (?:__attribute__\(\([^)]*\)+ )?%s\b[^;{]*\{'%re.escape(c1),pr)]
        if not f: return
        x=f[-1]
        if kind: 
            body='__attribute__((always_inline)) inline '+bd if 'inline' not in bd[:40] else bd
        else:
            nn='fw_'+re.sub(r'\W','_',sh)
            pr=pr[:x.end()]+' %s %s(%s) %s;'%(ret,nn,old,q)+pr[x.end():]
            body='__attribute__((always_inline)) inline %s %s::%s(%s)%s'%(ret,cls,nn,old,rest); sh=nn
    else: body='static inline __attribute__((always_inline)) %s fw_%s(%s)%s'%(re.sub(r'\b(static|inline)\b','',ret),sh,old,rest); sh='fw_'+sh; pr+=('%s %s(%s);\n'%(ret,m[2],old) if re.search(r'\b%s\('%m[2],bd[i:]) else '')
    A=[]
    if cls: A.append((('const ' if q=='const' else '')+cls,'*','self'))
    B={'int','u32','float','bool','u8','u16','s16','s8','char','double','unsigned','long','short','u64','s64'}
    for n,p in enumerate(P):
        if p=='void': continue
        if '(' in p or '[' in p: return
        mm=re.match(r'(.*?)\s*([&*]?)\s*(\w+)$',p)
        if p.endswith(('*','&')) or not mm[1] or (mm[2]=='' and (mm[3] in B or mm[1] in('const','struct'))):
            mm=re.match(r'(.*?)\s*([&*]?)$',p); A.append((mm[1],mm[2],'z%d'%n))
        else: A.append((mm[1],mm[2],mm[3]))
    return pr+body+'\n',ret,cls,sh,A,kind
def ch(A): return [('u32','u64') if a[1] else tuple(I.get(a[0],())) for a in A]
def make(p,c):
    pr,ret,cls,sh,A,kind=p; D=[];E=[]
    for (T,r,x),t in zip(A,c):
        if t is None: D.append('%s%s %s'%(T,r,x)); E.append(x)
        else:
            D.append('%s %s'%(t,x))
            E.append(('%s(%s*)%s%s'%('*' if r=='&' else '',T,'(u32)' if t=='u64' else '',x)) if r else '(%s)%s'%(T,x))
    if kind=='C': call='::new ((void*)(%s)) %s(%s)'%(E[0],cls,', '.join(E[1:])); ret='void'
    elif kind: call='%s* x_ = %s; x_->%s::%s()'%(cls,E[0],cls,sh)+('; %s::operator delete(x_)'%cls if kind=='D0' else ''); ret='void'
    elif cls: call='(%s)->%s(%s)'%(E[0],sh,', '.join(E[1:]))
    else: call='%s(%s)'%(sh,', '.join(E))
    return pr+'%s f(%s) { %s%s; }\n'%(ret,', '.join(D),'' if ret.split()[-1:]==['void'] else 'return ',call)
def go(a):
    s=open(S+'/keep/hj_%s.cpp'%a).read(); r0=bat.score(a,[s],w=1)[0][0]
    try: p=parts(s)
    except Exception as e: return a,r0,'ERR '+repr(e)[:80],None
    if not p: return a,r0,'noparse',None
    C=ch(p[4]); cur=[None]*len(C); tag='// as ._Z1fv %s\n'%a
    b=bat.score(a,[make(p,cur)+tag],w=1)[0][0]
    if b==999: return a,r0,'wrap999 '+getattr(bat.comp,'err','')[-200:].replace('\n',' '),None
    while 1:
        O=[]
        for i,o in enumerate(C):
            for t in (None,)+tuple(o):
                if t!=cur[i]: O.append(cur[:i]+[t]+cur[i+1:])
        if not O: break
        r=bat.score(a,[make(p,o)+tag for o in O],w=1)[0]; k=min(range(len(r)),key=lambda i:r[i])
        if r[k]<b: b=r[k]; cur=O[k]
        else: break
    if b<r0:
        src=make(p,cur); y,e=sym(src,r'_Z1f',a)
        if y: open(S+'/pt_%s.cpp'%a,'w').write(src+'// as %s %s\n'%(y,a))
        else: return a,r0,'nosym %d '%b+e[-150:].replace('\n',' '),None
        return a,r0,b,cur
    return a,r0,b,None
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as p:
        for a,r0,r,c in p.map(go,sys.argv[1:]):
            if c or os.environ.get('V') or isinstance(r,str): print(a,r0,r,c,flush=True)
