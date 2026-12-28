# rl.py: folds the lifter's raw `for (;;)` with jump-threaded copies of the exit test and the steps back into a counted loop
import re
def bal(s,i,o='(',c=')'):
    d=0
    for k in range(i,len(s)):
        d+=(s[k]==o)-(s[k]==c)
        if d==0: return k
    raise ValueError
def parse(s):
    """list of ('if',cond,then,else|None) ('blk',head,body) ('raw',text)"""
    R=[]; i=0; n=len(s)
    while i<n:
        if s[i].isspace(): i+=1; continue
        m=re.compile(r'if \(').match(s,i)
        if m:
            e=bal(s,m.end()-1); c=s[m.end():e]; k=e+1
            while s[k]==' ': k+=1
            if s[k]!='{':
                q=s.index(';',k); th=[('raw',s[k:q+1])]; k=q+1
            else: q=bal(s,k,'{','}'); th=parse(s[k+1:q]); k=q+1
            el=None; m2=re.compile(r'\s*else ').match(s,k)
            if m2:
                k=m2.end()
                if s[k]=='{': q=bal(s,k,'{','}'); el=parse(s[k+1:q]); k=q+1
                else: raise ValueError
            R.append(('if',c,th,el)); i=k; continue
        m=re.compile(r'(for|while|switch) \(').match(s,i)
        if m:
            e=bal(s,m.end()-1); k=e+1
            while s[k]==' ': k+=1
            if s[k]!='{': raise ValueError
            q=bal(s,k,'{','}'); R.append(('blk',s[i:e+1],s[k+1:q],'')); i=q+1; continue
        if s.startswith('do {',i):
            q=bal(s,i+3,'{','}'); e=s.index(';',q); R.append(('blk','do',s[i+4:q],s[q+1:e+1])); i=e+1; continue
        d=0; k=i
        while not (s[k]==';' and d==0): d+=(s[k] in '({[')-(s[k] in ')}]'); k+=1
        R.append(('raw',s[i:k+1])); i=k+1
    return R
def out(L):
    o=[]
    for x in L:
        if x[0]=='raw': o.append(x[1])
        elif x[0]=='mk': pass
        elif x[0]=='blk': o.append('%s { %s }%s'%(x[1],x[2].strip(),x[3]))
        else:
            t,e=x[2],x[3]
            if not t and e: o.append('if (%s) { %s }'%(neg(x[1]),out(e)))
            elif not t and not e: 
                if '(' in re.sub(r'\((?:s16|u16|s8|u8|FIELD)\(','',x[1]) and re.search(r'fn_|stub_',x[1]): o.append(x[1]+';')
            else: o.append('if (%s) { %s }'%(x[1],out(t))+(' else { %s }'%out(e) if e else ''))
    return ' '.join(o)
OP={'==':'!=','!=':'==','<':'>=','>=':'<','>':'<=','<=':'>'}
def split(c):
    d=0
    for k in range(len(c)):
        d+=(c[k] in '([')-(c[k] in ')]')
        if d==0:
            m=re.compile(r' (==|!=|<=|>=|<|>) ').match(c,k)
            if m and not re.search(r'&&|\|\|',c): return c[:k],m[1],c[m.end():]
def neg(c):
    q=split(c)
    return '%s %s %s'%(q[0],OP[q[1]],q[2]) if q else '!(%s)'%c
def norm(e):
    e=re.sub(r'\b[A-Z]+@','',e.strip())
    while True:
        o=e; e=re.sub(r'\((?:int|u32|s64|u64|long|char\*|void\*|LT)\)(?=[\w(])','',e)
        e=re.sub(r'(?<![\w])\((\w+)\)',r'\1',e)
        if e.startswith('(') and bal(e,0)==len(e)-1: e=e[1:-1]
        if e==o: return e.strip()
def asg(t):
    m=re.match(r'^(v\d+) = (.*);$',t[1]) if t[0]=='raw' else None
    return (m[1],norm(m[2])) if m else None
def fold(body):
    L=parse(body); why=fold.why=[]
    A=[]
    def walk(L):
        for x in L:
            if x[0]=='if': walk(x[2]); walk(x[3] or [])
            else:
                a=asg(x)
                if a: A.append(a)
    walk(L)
    st={}
    for x,e in A:
        m=re.match(r'^(v\d+) \+ (-?\d+)$',e)
        if m and m[1]==x: st[x]=int(m[2])
    # temporaries: y = x + c on some path, x = y at the end
    tmp={}
    for x,e in A:
        if re.match(r'^v\d+$',e):
            src=[q for y,q in A if y==e]
            c=set()
            for q in src:
                m=re.match(r'^(v\d+) \+ (-?\d+)$',q)
                c.add(int(m[2]) if m and m[1]==x else None)
            if src and len(c)==1 and None not in c and st.get(x,min(c))==min(c): st[x]=min(c); tmp[e]=x
    def isstep(x):
        a=asg(x)
        if not a: return False
        v,e=a
        if v in tmp: return re.match(r'^%s \+ %d$'%(tmp[v],st[tmp[v]]),e) is not None
        return v in st and (e=='%s + %d'%(v,st[v]) or tmp.get(e)==v)
    stats={'c':[]}
    def exitc(c,ty):
        """condition c true means leave: returns (var, op, bound) for the stay test on the value before the step, else None"""
        q=split(c)
        if not q: return None
        a,o,b=norm(q[0]),q[1],norm(q[2]); B=q[2]; 
        if re.match(r'^v\d+( \+ -?\d+)?$',b) and b.split()[0] in st and not (re.match(r'^v\d+',a) and a.split()[0] in st):
            a,b=b,a; B=q[0]; o={'<':'>','>':'<','<=':'>=','>=':'<='}.get(o,o)
        m=re.match(r'^(v\d+)(?: \+ (-?\d+))?$',a)
        if not m or m[1] not in st: return None
        k=int(m[2] or 0); s0=st[m[1]]
        if k!=s0:
            if not re.match(r'^-?\d+$',b): return None
            B=str(int(b)+s0-k)
        else: B=re.sub(r'^\((\d+)\)$',r'\1',B)
        return m[1],OP[o] if ty else o,norm(B) if re.match(r'^-?\d+$',norm(B)) else B
    class No(Exception): pass
    def real(L):
        return [('if',x[1],[('raw','break;')],None) if x[0]=='mk' else (('if',x[1],real(x[2]),real(x[3] or []) or None) if x[0]=='if' else x) for x in L]
    def marks(L):
        for x in L:
            if x[0]=='mk': stats['c'].append(x[2])
            elif x[0]=='if': marks(x[2]); marks(x[3] or [])
    def red(L):
        """-> (statements, ends): ends = 'end' when control has gone to the loop's end test on every path, None when it falls through"""
        R=[]; i=0
        while i<len(L):
            x=L[i]; rest=L[i+1:]
            if isstep(x):
                if all(isstep(y) or (y[0]=='raw' and y[1] in('break;','continue;')) for y in rest):
                    if rest and rest[-1][1]=='continue;': return R,'end'
                    if rest and rest[-1][1]=='break;': return R,'brk'
                    return R,'step'
                # steps, then a final test on the stepped value
                k=i
                while k<len(L) and isstep(L[k]): k+=1
                y=L[k:]
                if len(y)==1 and y[0][0]=='if' and out(y[0][2])=='break;' and not y[0][3]:
                    q=split(y[0][1])
                    if q and norm(q[0]) in st:
                        stats['c'].append((norm(q[0]),OP[q[1]],q[2])); return R,'end'
                why.append(out(L[i:])[:160]); raise No("1")
            if x[0]=='raw' and x[1]=='continue;': raise No("2")
            if x[0]=='raw' and x[1]=='break;': return R,'brk'
            if x[0]=='if':
                t,te=red(x[2]); e,ee=red(x[3] or [])
                if not x[3]: ee=None
                for (b,be,ty) in ((t,te,1),(e,ee,0)):
                    if be=='brk':
                        if b or (te=='brk' and ee=='brk'): why.append(out(b)[-60:]+"|"+x[1][:30]); raise No("3")
                        q=exitc(x[1],ty)
                        if not q: why.append(x[1][:80]); raise No("4")
                        mk=('mk',x[1] if ty else neg(x[1]),q)
                if te=='brk':
                    # leave test: the other path goes on to the steps
                    r,re_=red((x[3] or [])+rest) if ee is None or not x[3] else (e,ee)
                    if re_=='brk': re_='end'
                    if r and not re_: why.append(out(r)[:80]+str(re_)); raise No("6")
                    if r:
                        if re_!='step' and re_!='end': why.append(out(r)[:80]+str(re_)); raise No("6")
                        return R+[('if',mk[1],[('raw','break;')],None)]+r,re_
                    return R+[mk],(re_ or 'fall')
                if ee=='brk':
                    if t: raise No("7")
                    r,re_=red(rest)
                    if r:
                        if re_ in('step','end'): return R+[('if',mk[1],[('raw','break;')],None)]+r,re_
                        raise No("8")
                    return R+[mk],(re_ if re_ and re_!='brk' else 'fall')
                if te=='fall' or ee=='fall':
                    r,re_=red(rest)
                    if r:
                        R.append(('if',x[1],real(t),real(e) or None)); return R+r,re_
                    R.append(('if',x[1],t,e or None)); return R,(re_ if re_ and re_!='brk' else 'fall')
                if te and ee: R.append(('if',x[1],t,e)); return R,('end' if 'end' in(te,ee) else 'step')
                if te=='step' and rest and not ee: 
                    pass
                if te or ee:
                    r,re_=red(rest)
                    if te: R.append(('if',x[1],t,(e+r) or None))
                    else: R.append(('if',x[1],t+r,e or None))
                    return R,(re_ or 'end') if re_!='brk' else 'end'
                R.append(('if',x[1],t,e or None)); i+=1; continue
            if x[0]=='blk' or not x[1].startswith('return'): R.append(x)
            else: R.append(x); return R,'end'
            i+=1
        return R,None
    R,e=red(L); marks(R)
    if not stats['c']: return None
    V={}
    for v,o,b in stats['c']:
        if o=='!=' and re.match(r'^-?\d+$',norm(b)): o='<'; b=norm(b)
        if o=='<=' and re.match(r'^-?\d+$',norm(b)): o='<'; b=str(int(norm(b))+1)
        V.setdefault((v,o,norm(b)),b)
    if len(V)!=1: return None
    (v,o,_),b=list(V.items())[0]
    if st[v]!=1 and o!='<': return None
    return v,o,b,st,out(R),set(tmp)
PURE=re.compile(r'(?:fn|stub)_\w+\(|->vf\d+\(|\+\+|--|\w\)\(')
def dce(s,void=False):
    """drops assignments to v/t variables whose value never reaches anything but other dropped ones; void: a returned variable is not a use"""
    A=[]
    for m in re.finditer(r'(?<=[;{} ])([vt]\d+) = ',s):
        d=0
        for k in range(m.end(),len(s)):
            if s[k]==';' and d==0: break
            d+=(s[k] in '({[')-(s[k] in ')}]')
            if d<0: break
        if s[k]!=';': continue
        A.append((m.start(),k+1,m[1],s[m.end():k]))
    W={a[2] for a in A}
    if not W: return s
    # text outside the assignments' right sides
    rest=[];p=0
    for a,b,_,_ in A:
        if a<p: return s
        rest.append(s[p:a]); p=b
    rest.append(s[p:]); r=' '.join(rest)
    r=re.sub(r'(?:int|u32|s64|u64|u16|s16|u8|s8|LT|char\*|void\*|float|double|vec) [vt]\d+;','',r)
    if void: r=re.sub(r'\breturn \(?(?:\((?:void\*|int|u32|char\*)\))?\(?[vt]\d+\)?\)?;','return;',r)
    live=set(re.findall(r'\b[vt]\d+\b',r))&W; ch=True
    while ch:
        ch=False
        for _,_,x,e in A:
            if x in live or PURE.search(e):
                for y in re.findall(r'\b[vt]\d+\b',e):
                    if y in W and y not in live: live.add(y); ch=True
    dead=W-live
    if not dead: return s
    o=[];p=0
    for a,b,x,e in A:
        o.append(s[p:a]); p=b
        if x in dead:
            if PURE.search(e):
                c=e
                while True:
                    q=re.sub(r'^\((?:int|u32|char\*|void\*|u16|s16|float)\)','',c).strip()
                    if q.startswith('(') and bal(q,0)==len(q)-1: q=q[1:-1]
                    if q==c: break
                    c=q
                o.append(c+';')
        else: o.append(s[a:b])
    o.append(s[p:]); s=''.join(o)
    if void: s=re.sub(r'\breturn \(?(?:\((?:void\*|int|u32|char\*)\))?\(?(?:%s)\)?\)?;'%'|'.join(sorted(dead)),'return;',s)
    for x in dead: s=re.sub(r'(?:int|u32|s64|u64|u16|s16|u8|s8|LT|char\*|void\*) %s; ?'%x,'',s)
    return re.sub(r' else \{\s*\}','',s)
def rawloops(s,log=None):
    p=0
    while True:
        i=s.find('for (;;) {',p)
        if i<0: return s
        k=s.index('{',i); e=bal(s,k,'{','}'); p=i+5
        body=rawloops(s[k+1:e],log)
        try: r=fold(body.strip())
        except Exception as x:
            if log is not None: log.append(type(x).__name__+str(x)[:12])
            r=None
            if log is not None: log+=getattr(fold,'why',[])
        if not r: continue
        v,o,b,st,t,tmp=r
        # initial value of the counter, in the run of assignments before the loop
        m=re.search(r'((?:\b[vt]\d+ = [^;]*; ?)+)$',s[:i]); pre=s[:i]; init=''
        if m:
            q=re.search(r'\b%s = ([^;]*); ?'%v,m[1])
            if q and not re.search(r'\b%s\b'%v,m[1][q.end():]): init='%s = %s'%(v,norm(q[1])); pre=s[:m.start()]+m[1][:q.start()]+m[1][q.end():]
        inc=['%s++'%v if st[v]==1 else '%s += %d'%(v,st[v])]+['%s += %d'%(x,c) for x,c in st.items() if x!=v]
        n='for (%s; %s %s %s; %s) { %s }'%(init,v,o,b,', '.join(inc),t)
        s=pre+n+s[e+1:]; p=len(pre)+5
if __name__=='__main__':
    import sys,glob
    F=[f for f in (['build/menu/src/%s.cpp'%a for a in sys.argv[1:]] or sorted(glob.glob('build/menu/src/*.cpp')))]
    n=k=0
    for f in F:
        s=open(f).read()
        if 'for (;;)' not in s: continue
        n+=1; lg=[]; s=dce(s,'v' in sys.argv[0] or True); t=rawloops(s,lg); g=t.count('for (;;)')<s.count('for (;;)'); k+=g
        if sys.argv[1:]: print(f,lg); print(t[t.index('fn_@A('):] if 'fn_@A(' in t else t[-1500:])
        else: print(f[-12:-4],'ok' if g else lg,end='; ')
    print(n,k)
