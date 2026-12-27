"""mt.py FILES: climb over member types (int/u32/pointer), parameter types of f, shared `return K` blocks (goto) and swapped comparisons"""
import re,os,sys,bat
S=os.environ['S']; MX=int(os.environ.get('MX','45')); fl=os.environ.get('FL','-O2').split(); TL=float(os.environ.get('TL','60'))
import time
MB=re.compile(r'(?<=[{;] )((?:unsigned )?\w+\*?) (m_\w+|[a-z])((?:\[\w+\])?);')
MAN={'int':'i','u32':'j','void*':'Pv'}
def split(s):
    # split `T a, b;` members inside struct bodies
    def one(m):
        b=m[0]
        def d(k):
            if '(' in k[0]: return k[0]
            ty,ns=k[1],k[2]; return ' '.join('%s %s;'%(ty,n.strip()) for n in ns.split(','))
        return re.sub(r'(?<=[{;] )(int|u32|u16|u8|s16|float) ((?:\w+(?:\[\w+\])?, )+\w+(?:\[\w+\])?);',d,b)
    return re.sub(r'struct \w+ \{[^\n]*',one,s)
def muts(s):
    out=[]; head_end=s.rfind(' f('); head_end=max(head_end,s.rfind('*f('))
    for m in MB.finditer(s,0,head_end):
        t=m[1]
        if t not in ('int','u32','void*','char*'): continue
        for n in ('int','u32','void*','char*'):
            if n!=t and not (n in('void*','char*') and m[3]): out.append(s[:m.start()]+'%s %s%s;'%(n,m[2],m[3])+s[m.end():])
    body=s[head_end:]
    K={}
    for m in re.finditer(r'return (-?\w+);',body): 
        if re.match(r'-?\d|0x',m[1]): K.setdefault(m[1],[]).append(m)
    for k,L in K.items():
        if len(L)<2: continue
        for c in range(len(L)):
            b=body; 
            for j in range(len(L)-1,-1,-1):
                b=b[:L[j].start()]+('{ bad_: return %s; }'%k if j==c else 'goto bad_;')+b[L[j].end():]
            if 'bad_' not in body: out.append(s[:head_end]+b)
        e=body.rindex('}')
        if 'bad_' not in body: out.append(s[:head_end]+re.sub(r'return '+re.escape(k)+';','goto bad_;',body[:e])+' bad_: return %s; '%k+body[e:])
    for m in re.finditer(r'\(([\w>.\-\[\]]+) (<|>|<=|>=|==|!=) ([\w>.\-\[\]]+)\)',body):
        f={'<':'>','>':'<','<=':'>=','>=':'<=','==':'==','!=':'!='}[m[2]]
        out.append(s[:head_end]+body[:m.start()]+'(%s %s %s)'%(m[3],f,m[1])+body[m.end():])
    # parameter types of f with the mangled name
    m=re.search(r'\bf\(([^)]*)\)',s[head_end:]); t=re.search(r'// as \._Z1f(\S+) ',s)
    if m and t:
        ps=[p.strip() for p in m[1].split(',')]; simple=[]
        for i,p in enumerate(ps):
            q=re.match(r'(int|u32|void\*) (\w+)$',p)
            if not q or 'S' in t[1]: continue
            for n in ('int','u32','void*'):
                if n==q[1]: continue
                # recompute mangling only when the token list is simple
                tk=re.findall(r'(?:P|K)*(?:\d+\w+?(?=P|\d|$)|[a-z])',t[1])
                if ''.join(tk)!=t[1] or len(tk)!=len(ps) or tk[i]!=MAN[q[1]]: continue
                tk2=list(tk); tk2[i]=MAN[n]
                if sum(x=='Pv' for x in tk2)>1: continue
                ps2=list(ps); ps2[i]=n+' '+q[2]
                x=s[:head_end]+s[head_end:].replace('f('+m[1]+')','f('+', '.join(ps2)+')',1)
                out.append(x.replace('._Z1f'+t[1]+' ','._Z1f'+''.join(tk2)+' '))
    return out
if __name__=='__main__':
  for f in sys.argv[1:]:
    s=open(f).read(); a=re.search(r'// as \S+ ([0-9a-f]{8})',s)[1]; t0=time.time()
    try:
        s=split(s); r,_=bat.score(a,[s],fl=fl); b0=best=r[0]
        if best==0 or best>MX: continue
        while best and time.time()-t0<TL:
            V=list(dict.fromkeys(muts(s))); br=(best,s)
            for i in range(0,len(V),40):
                r,_=bat.score(a,V[i:i+40],fl=fl); m=min(r)
                if m<br[0]: br=(m,V[i+r.index(m)])
                if m==0 or time.time()-t0>TL: break
            if br[0]>=best: break
            best,s=br
    except Exception as e: print(a,'ERR',repr(e)[:100],flush=True); continue
    print(a,b0,'->',best,flush=True)
    if best<b0: open(S+('/gm/u2_%s.cpp' if best==0 else '/rtok/near_%s.cpp')%a,'w').write(s)
