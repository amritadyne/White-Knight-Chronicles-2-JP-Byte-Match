import os
# conv.py ADDR...: turn the lifter's draft of a menu function into a tidy template in build/menu/src/ADDR.cpp
import sys,re,subprocess
NAR=r'(?:unsigned |signed |const )*(?:struct )?(?:int|u32|s32|u64|s64|void|char|float|double|long long|unk_\w+|vector float)\s*\**|(?:u8|s8|u16|s16|short|bool|unsigned char|signed char|unsigned short)\s*\*+'
API={ # fixed prototypes (last-argument types learned from matched code)
 'fn_0004dfc8':('void','WW*','void*','u32','int','bool'),'fn_00bc8110':('void','WW*','void*','u32','int','bool'),
 'fn_00048e64':('u32','WW*','int','u32'),'fn_00bc8c70':('u32','WW*','int','u32')}
DBG=0
def isui(f): 
    a=int(f[3:11],16); return 0x44000<=a<0x5c000 or 0xbc7c00<=a<0xbcc000
def split(s):
    r=[];d=0;c=''
    for ch in s:
        if ch in '([{': d+=1
        if ch in ')]}': d-=1
        if ch==',' and d==0: r.append(c.strip()); c=''
        else: c+=ch
    if c.strip(): r.append(c.strip())
    return r
def close(s,i):
    d=0
    for j in range(i,len(s)):
        if s[j]=='(': d+=1
        if s[j]==')':
            d-=1
            if d==0: return j
def fcast(b,m,j):
    if m.start() and (b[m.start()-1].isalnum() or b[m.start()-1]=='_'): return b[:m.start()]+'('+m[1]+b[m.end()-1:j+1]+')'+b[j+1:]
    return b[:m.start()]+m[1]+b[m.end()-1:]
def bits(body,fld):
    # flag words: 1-bit fields read, cleared and set
    import random
    B={}
    for m in re.finditer(r'\(\((s->a\d+) >> (\d+)\) & 0x1\)',body): B.setdefault(m[1],set()).add(int(m[2]))
    def ev(F,x):
        if re.search(r'[^\sx0-9a-fA-F()<>|&]',x.replace(F,'')): return None
        c=compile(re.sub(r'\b(\d+)u\b',r'\1',x).replace(F,'X').strip(),'e','eval'); g=lambda v:eval(c,{'X':v})&0xffffffff
        A=g(0xffffffff); O=g(0)
        for _ in range(8):
            v=random.getrandbits(32)
            if g(v)!=(v&A)|O: return None
        return A,O
    st=[]
    for m in re.finditer(r'\b(s->a\d+) = ([^;=]+);',body):
        F=m[1]
        if F not in m[2] or not re.search(r'<<|\|',m[2]): continue
        try: q=ev(F,m[2])
        except Exception: q=None
        if q: st.append((m[0],F,m[2],q))
    for t,F,x,(A,O) in st:
        if '<<' in x and A!=0xffffffff: B.setdefault(F,set()).update(k for k in range(32) if not (A>>k)&1)
    for t,F,x,(A,O) in st:
        if F not in B: continue
        z=[k for k in range(32) if not ((A|O)>>k)&1]; o=[k for k in range(32) if (O>>k)&1]
        sh=[]
        for y in re.findall(r'<< (\d+)\)',x):
            if int(y) not in sh: sh.append(int(y))
        z.sort(key=lambda k:sh.index(31-k) if 31-k in sh else 99)
        B[F].update(z+o); n=F[4:]
        body=body.replace(t,' '.join(['s->b%s.b%d = 0;'%(n,k) for k in z]+['s->b%s.b%d = 1;'%(n,k) for k in o]))
    for F,ks in B.items():
        body=re.sub(r'\(\(%s >> (\d+)\) & 0x1\)'%F,lambda m:'s->b%s.b%s'%(F[4:],m[1]),body)
    return body,{int(F[4:]) for F in B}
def simp(t):
    for _ in range(6): t=re.sub(r'(?<![\w])\((-?[\w.]+|&?\w+(?:->\w+|\.\w+)+|&\w+)\)(?!\s*\()',r'\1',t)
    for _ in range(4):
        # drop doubled or argument-level parentheses
        i=0;o=[]
        while i<len(t):
            if t[i]=='(' and (i==0 or t[i-1] in '(,' or t[i-2:i]==', ' or t[i-2:i]=='= '):
                j=close(t,i)
                if j and j+1<len(t) and t[j+1] in '),;': t=t[:i]+t[i+1:j]+t[j+1:]; continue
            i+=1
    return t
SZZ={'u8':1,'s8':1,'char':1,'bool':1,'u16':2,'s16':2,'short':2,'u64':8,'s64':8,'double':8}
def subs(b):
    while True:
        m=re.search(r'\(\((\w+) ?(\**)\*\)\(',b)
        i=0; ok=False
        for m in re.finditer(r'\(\((\w+) ?(\**)\*\)\(',b):
            j=close(b,m.start()); k=close(b,m.end()-1)
            if j!=k+1 or b[j+1:j+2]!='[': continue
            e=b.index(']',j); ix=b[j+2:e]
            if '[' in ix: continue
            t=m[1]+m[2]; z=4 if m[2] else SZZ.get(m[1],4)
            off=str(int(ix,0)*z) if re.match(r'^(0x)?[0-9a-f]+$',ix) else '(%s) * %d'%(ix,z)
            b=b[:m.start()]+'FIELD<%s>(%s, %s)'%(t,b[m.end():k],off)+b[e+1:]; ok=True; break
        if not ok: return b
import json
ARGC=json.load(open('tools/research/menu/argc.json')) if os.environ.get('TR','1')=='1' else {}
def trunc(t,a):
    """cuts the arguments the lifter invents from leftover registers (true counts: argc.json, from all call sites)"""
    keep=set()
    for ps in (0,1):
        for m in reversed(list(re.finditer(r'\b(fn_\w{8})\(',t))):
            n=ARGC.get(m[1])
            if not n or m[1]=='fn_'+a or m[1] in keep: continue
            i=m.end()-1; d=0; k=0; C=[i]
            for j in range(i,len(t)):
                c=t[j]
                if c in '([{': d+=1
                elif c in ')]}':
                    d-=1
                    if d==0: break
                elif c==',' and d==1: C.append(j); k+=1
            if k>=n:
                if ps==0:
                    for x in t[C[n]+1:j].split(','):
                        if re.match(r'^\s*(?:\(\w+\))?\(?-?(?:\d+u?|0x[0-9a-f]+)\)?\s*$',x): keep.add(m[1])
                else: t=t[:C[n]]+t[j:]
    return t
def post(s):
    F=set(re.findall(r'\bfloat (f_\w+);',s))-set(re.findall(r'\b(?:u32|u16|int|u8|char\*|void\*) (f_\w+);',s))
    s=re.sub(r'\bs16\(((?:[\w>.-]+)(?:->|\.)(f_\w+))\)',lambda m:'(short)(%s)'%m[1] if m[2] in F else m[0],s)
    s=re.sub(r'\b(?:void|int) (fn_00bc2f30|fn_00bc2ee0|fn_00bc2f10)\(',r'void* \1(',s)
    s=re.sub(r'\bs16\((v\d+) << (\d+)\)',lambda m:'s16((int)%s * %d)'%(m[1],1<<int(m[2])),s)
    s=re.sub(r'\bFIELD\(([\w*]+), \(char\*\)((?:\(char\*\))?\w+) \+ (-?\d+), (\d+)\)',lambda m:'FIELD(%s, %s, %d)'%(m[1],m[2],int(m[3])+int(m[4])),s)
    if re.search(r'\bfn_00048e64\((?:d|w), \(int\)\(?s->',s): s=re.sub(r'\bfn_00048e64\(WW\*, int,','fn_00048e64(WW*, u32,',s); s=re.sub(r'\bfn_00048e64\((d|w), \(int\)\((s->\w+)\)',r'fn_00048e64(\1, \2',s)
    t=re.sub(r'\bs16\(FIELD\(u16, (t\d+), 2\)\)',r'((FF2*)\1)->f2',s)
    if t!=s:
        h=re.search(r'(?m)^[\w\* ]+fn_@A\(',t)
        if h: s=t[:h.start()]+'struct FF2 { u16 z; short f2; };\n'+t[h.start():]
    try:
        import absx; s=absx.absx(s)
    except Exception: pass
    n=0; i=s.find('fn_@A(')
    for f in set(re.findall(r'\bu8 (a\d+);',s[:i])):
        b=s[i:]
        if re.sub(r'->%s\b(?: (?:==|!=) 0\b| = \((?:u8|bool)\)\([01]\)| = [01];|(?= *(?:&&|\|\||\))))'%f,'',b).count('->%s '%f)==0 and not re.search(r'&\w+->%s\b'%f,b): s=re.sub(r'\bu8 %s;'%f,'FLT %s;'%f,s,count=1); n+=1; i=s.find('fn_@A(')
    if n:
        h=s.index('struct '); h=s.rfind('\n',0,h)+1; s=s[:h]+'@{typedef u8 FLT;@|typedef bool FLT;@}\n'+s[h:]
    try:
        import walk; t,n=walk.walk(s); s=t if n>0 else s
    except Exception: pass
    return s
def conv(a,quiet=False,cast=False):
    import fast; fast.lift(a)
    t=open('build/try/f_%s.cpp'%a).read()
    t=trunc(t,a)
    U='unk_'+a+'_'
    proto={}
    for m in re.finditer(r'^(?:static )?(\w[\w ]*?\**) (?:__attribute__\(\(noinline\)\) )?((?:fn|stub)_\w+)\((.*?)\)(?:;| \{)',t,re.M):
        if m[2]!='fn_'+a: proto[m[2]]=(m[1].strip(),[re.sub(r'\s*p\d+$','',x) for x in split(m[3])])
    sd={}
    for m in re.finditer(r'^struct (unk_\w+) \{\n(.*?)^\};',t,re.M|re.S): sd[m[1]]=m[2]
    ext=re.findall(r'^extern (?:const )?([\w ]+?\**) (g_\w+?)(\[\w*\])?;',t,re.M)
    m=re.search(r'^([\w ]+?\**) fn_%s\((.*?)\) \{\n(.*?)^\}'%a,t,re.M|re.S)
    ret,pars,body=m[1],split(m[2]),m[3]
    pars=[p for p in pars if 'vector float' not in p]
    decl={}
    for m in re.finditer(r'^    (\w[\w ]*?\**) (\w+);$',body,re.M): decl[m[2]]=m[1]
    body=re.sub(r'^    (\w[\w ]*?\**) (\w+);\n','',body,flags=re.M)
    arr=re.findall(r'^    (\w[\w ]*?\** \w+\[\w+\](?: __attribute__\(\(.*?\)\))?;)$',body,re.M)
    body=re.sub(r'^    \w[\w ]*?\** \w+\[\w+\](?: __attribute__\(\(.*?\)\))?;\n','',body,flags=re.M)
    body=re.sub(r'\b(\d{10})\b',lambda m:m[1]+('u' if int(m[1])>0x7fffffff else ''),body)
    body=re.sub(r'\s*\n\s*',' ',body).strip()
    body=re.sub(r'FIELD\((\w+\**), ',lambda m:'FIELD<%s>('%m[1],body); body=subs(body)
    # virtual calls through a class made for the call: keep the cast
    vc=set(re.findall(r'\(\((unk_\w+_vc\w*)\*\)\(',body))
    body=re.sub(r'\(\((unk_\w+_vc\w*)\*\)\((\w+)\)\)->',r'VC<\1,\2>->',body)
    # ((T*)(&a0->f_N))[k] : another member
    def ar(m):
        z=SZZ.get(m[1],4) if not m[2] else 4
        return 'FIELD<%s%s>(%s, %d)'%(m[1],m[2],m[3],int(m[4],16)+int(m[5])*z)
    body=re.sub(r'\(\((\w+) ?(\**)\*\)\(&(a\d+)->f_([0-9a-f]+)\)\)\[(\d+)\]',ar,body)
    body=re.sub(r'\(\((?:\w+ ?\*+)\)\((\(&g_\w+\)->[\w>.-]+)\)\)',lambda m:('(%s)' if m.start() and (body[m.start()-1].isalnum() or body[m.start()-1]=='_') else '%s')%m[1],body)
    body=re.sub(r'\(&(g_\w+)\)->',r'\1.',body)
    body=re.sub(r'\((u8|s8|u16|s16|short|bool|unsigned char|signed char|unsigned short)\)([A-Za-z_]\w*)(?![\w(]|->|\.)',r'(\1)(\2)',body)
    body=re.sub(r'\((?:u8|s8|u16|s16|short|unsigned char)\)(\d+)\b',r'\1',body)
    body=body.replace('(char*)','CHP@')
    body=re.sub(r'\((u8|s8|u16|s16|short|bool|unsigned char|signed char|unsigned short)\)\(',lambda m:{'unsigned char':'u8','signed char':'s8','unsigned short':'u16','short':'s16'}.get(m[1],m[1])+'(',body)
    i=0
    while True:
        m=re.compile(r'\((int|u32|float)\)\(').search(body,i)
        if not m: break
        j=close(body,m.end()-1)
        inn=body[m.end():j]; fl=[x for x in decl if decl[x]=='float' and re.search(r'(?<![(,] )(?<!, )\b%s\b'%x,inn)]
        if m[1]!='float' and fl and not re.search(r'\b(fn|stub)_|int\(|int\)',inn): body=fcast(body,m,j); i=m.start()+len(m[1]); continue
        if m[1]!='float' and re.search(r'\d\.\d*(e-?\d+)?f|\(float\)|float\(',body[m.end():j]) and not re.search(r'\b(fn|stub)_',body[m.end():j]) or m[1]=='float' and not re.match(r'^-?[\d.]+f$',body[m.end():j]): body=fcast(body,m,j); i=m.start()+len(m[1])
        else: i=m.start()+1
    for _ in range(3): body=re.sub(r'\((?:%s)\)(?=[\(\w&*-])'%NAR,'',body)
    body=simp(body); body=body.replace(' * 1)',')').replace(' * 1,',',')
    body=re.sub(r'= (?:u8|u16|s16|s8)\((\w+)\);',r'= \1;',body)
    for x in decl:
        if decl[x]=='void*':
            if re.search(r'\b%s = \(?%s \+ 1\)?;|\b%s\+\+'%(x,x,x),body) and re.search(r'\b%s = -?\d+;'%x,body): decl[x]='int'
            else:
                q=re.search(r'\b%s = \(?(fn_\w+)\('%x,body); decl[x]='u32' if cast==2 or q and isui(q[1]) else 'char*'
    # names: parameters
    types={}; P=[]
    for p in pars:
        mm=re.match(r'(.*?\**)\s*(\w+)$',p); types[mm[2]]=mm[1]; P.append(mm[2])
    body=re.sub(r'&(a\d+)->f_([0-9a-f]+)\b(?!\[)',lambda m:'(CHP@%s + %d)'%(m[1],int(m[2],16)),body)
    def ff(b):
        while True:
            m=re.search(r'FIELD<(\w+\**)>\(\(*CHP@(a\d+) \+ (\d+)\)*, (\d+)\)',b)
            if not m: return b
            n=m[0].count('(')-m[0].count(')')
            if n: return b
            b=b[:m.start()]+'FIELD<%s>(%s, %d)'%(m[1],m[2],int(m[3])+int(m[4]))+b[m.end():]
    body=ff(body)
    body=re.sub(r'FIELD<(\w+\**)>\(CHP@(a\d+), ',r'FIELD<\1>(\2, ',body)
    fld={}  # base -> {off: type}
    wpar=None
    for p in P[1:]:
        if types[p]==U+p+'*' and 'f_194' in sd.get(U+p,'') : wpar=p
        elif re.search(r'FIELD<\w+>\(%s, 404\)'%p,body): wpar=p
    # lifter struct members of the parameters -> decimal names
    for p in P:
        if types[p].startswith(U) and types[p][:-1] in sd:
            d=sd[types[p][:-1]]
            for mm in re.finditer(r'^    ([\w ]+?\**) f_([0-9a-f]+)(\[\w+\])?;',d,re.M):
                if re.search(r'\b%s->f_%s\b'%(p,mm[2]),body): fld.setdefault(p,{})[int(mm[2],16)]=mm[1]+('|'+mm[3] if mm[3] else '')
            body=re.sub(r'\b%s->f_([0-9a-f]+)\b'%p,lambda m:'%s->a%d'%(p,int(m[1],16)),body)
            types[p+'v']=re.findall(r'^    virtual .*$',d,re.M)
    # FIELD<T>(path, off)
    for _ in range(12):
        n=0; i=0
        while True:
            m=re.compile(r'FIELD<(\w+\**)>\(').search(body,i)
            if not m: break
            j=close(body,m.end()-1); q=split(body[m.end():j])
            if len(q)==2 and re.match(r'^(a\d+)(->a\d+)*$',q[0]) and re.match(r'^\d+$',q[1]):
                fld.setdefault(q[0],{}).setdefault(int(q[1]),m[1]); body=body[:m.start()]+'%s->a%s'%(q[0],q[1])+body[j+1:]; n+=1
            i=m.start()+1
        body=simp(body)
        if not n: break
    body=re.sub(r'FIELD<(\w+\**)>\(',r'FIELD(\1, ',body)
    # `for (;;)` with the exit test before the increment -> a counted loop
    def loops(b):
        i=0
        while True:
            m=re.compile(r'\b(v\d+) = (?:\(int\))?(\d+); ((?:v\d+ = [^;{}]*; )*)for \(;;\) \{ ').search(b,i)
            if not m: return b
            j=b.index('{',m.end()-2); d=0
            for e in range(j,len(b)):
                d+=(b[e]=='{')-(b[e]=='}')
                if d==0: break
            x=b[j+1:e]; v=m[1]
            t=r'if \(\(?%s \+ 1\)? == (\d+)\) \{ (?:%s = %s \+ 1; )?break; \} (?:(v\d+) = %s \+ 1;|())'%(v,v,v,v)
            q=re.findall(t,x)
            if q and len({z[0] for z in q})==1:
                n=q[0][0]; y=re.sub(t,'',x)
                for z in {z[1] for z in q if z[1]}: y=re.sub(r'%s = %s;'%(v,z),'',y)
                y=re.sub(r'%s = %s \+ 1;'%(v,v),'',y)
                if not re.search(r'\b%s = '%v,y) and 'break;' not in y:
                    b=b[:m.start()]+m[3]+'for (%s = %s; %s < %s; %s++) {'%(v,m[2],v,n,v)+y+b[e:]; continue
            # `if (v == N) { A; v = v + 1; break; } if (c) { x; v = v + 1; continue; } y; v = v + 1;`
            q=re.search(r'if \(%s == (\d+)\) \{ ([^{}]*?)%s = %s \+ 1; break; \} '%(v,v,v),x)
            if q:
                y=x[:q.start()]+x[q.end():]; y=re.sub(r'\b%s = %s \+ 1; '%(v,v),'',y)
                y=re.sub(r'if (\([^{}]*?\)) \{ ([^{}]*?)continue; \} (.*)$',r'if \1 { \2} else { \3} ',y)
                if not re.search(r'\b%s = '%v,y) and 'break;' not in y and 'continue;' not in y:
                    b=b[:m.start()]+m[3]+'for (%s = %s; %s < %d; %s++) {'%(v,m[2],v,int(q[1])+1,v)+y+b[e:]; continue
            i=m.start()+1
    def nest(b):
        # s16(u16(s16(x))) -> s16(x), u16(u16(x)) -> u16(x)
        for pat,o,c in ((r'\bs16\(u16\(s16\(','s16(',2),(r'\bu16\(u16\(','u16(',1),(r'\bs16\(s16\(','s16(',1),(r'\bu8\(u8\(','u8(',1),(r'\b(?:u32|int)\((?=s16\()','',1)):
            i=0
            while True:
                m=re.compile(pat).search(b,i)
                if not m: break
                j=close(b,b.index('(',m.start()))
                if j is not None and b[j-c+1 if c>1 or o else j:j+1]==')'*c or (o=='' and j and b[j]==')'):
                    if o=='' and close(b,b.index('(',m.end()))!=j-1: i=m.end(); continue
                    b=b[:m.start()]+o+b[m.end():j-(c if o else 1)+1]+(')' if 0 else '')+b[j+1:] if o=='' else b[:m.start()]+o+b[m.end():j+1-c]+b[j+1:]
                    continue
                i=m.end()
        return b
    body=nest(body)
    def dol(b):
        i=0
        while True:
            m=re.compile(r'\b(v\d+) = (\d+); ((?:v\d+ = [^;{}]*; )*)do \{ ').search(b,i)
            if not m: return b
            j=b.index('{',m.end()-2); d=0
            for e in range(j,len(b)):
                d+=(b[e]=='{')-(b[e]=='}')
                if d==0: break
            v=m[1]; q=re.match(r'\} while \(\(?%s\)? != \(?(\d+)\)?\);'%v,b[e:]); y=b[j+1:e]; y2=re.sub(r'\b%s = \(?%s \+ 1\)?; '%(v,v),'',y)
            if not q or y2==y or re.search(r'\b%s = '%v,y2) or 'break;' in y or 'continue;' in y: i=m.start()+1; continue
            b=b[:m.start()]+m[3]+'for (%s = %s; %s < %s; %s++) {'%(v,m[2],v,q[1],v)+y2+'}'+b[e+q.end():]
    body=dol(body)
    if DBG: print(body[body.find('for (;;)')-60:][:2500])
    import loops as rl
    try: b0=body; body=rl.rawloops(rl.dce(body))
    except Exception: body=b0
    body=loops(body)
    # `a = s16(b + 1); b = b + 1;` : one 16-bit counter
    for m in list(re.finditer(r'\b(v\d+) = \(?(s16|u16|u8)\((v\d+) \+ 1\)\)?; \3 = \3 \+ 1;',body)):
        if m[0] not in body: continue
        A,T,B=m[1],m[2],m[3]
        if body.count(m[0])==len(re.findall(r'\b%s = %s \+ 1;'%(B,B),body)) and re.search(r'\b%s = 0;'%B,body):
            body=body.replace(m[0],A+'++;').replace('%s(%s + 1)'%(T,B),'%s(%s + 1)'%(T,A)); body=re.sub(r'\b%s = 0; ?'%B,'',body); decl[A]={'s16':'short','u16':'u16','u8':'u8'}[T]
            body=re.sub(r'if \(\(?%s\(%s \+ 1\)\)? (<=|<) (\d+)\) \{ %s\+\+; \} else \{ %s = 0; ([^{}]*)\}'%(T,A,A,A),lambda z:'if (++%s > %d) { %s = 0; %s}'%(A,int(z[2])-(z[1]=='<'),A,z[3])               ,body)
            body=re.sub(r'if \(\(?%s\(%s \+ 1\)\)? (<=|<) (\d+)\) \{ %s\+\+; \} else \{ '%(T,A,A),lambda z:'if (++%s > %d) { '%(A,int(z[2])-(z[1]=='<')),body)
    # a value returned only because r3 still holds a call's result: void
    rv=set(re.findall(r'\breturn \(?([\w>.-]+)\)?;',body))
    if ret!='void' and rv and not re.search(r'\breturn(?! \(?[\w>.-]+\)?;)(?!;)',body):
        S0=set(rv); ok=True; D=[]
        while True:
            N=set()
            for x in S0:
                if re.match(r'^v\d+$',x):
                    for q in re.findall(r'\b%s = ([^;]+);'%x,body): N.add(q.strip('()'))
            if N<=S0: break
            S0|=N
        for x in S0:
            if re.match(r'^v\d+$',x):
                # read anywhere else?
                rd=len(re.findall(r'\b%s\b'%x,body))-len(re.findall(r'\b%s = '%x,body))-len(re.findall(r'\breturn \(?%s\)?;'%x,body))-sum(len(re.findall(r'\b%s = \(?%s\)?;'%(re.escape(y),re.escape(x)),body)) for y in S0)
                if rd: ok=False
            elif not (re.match(r'^t\d+$',x) or x in P): ok=False
        if ok and any(re.match(r'^t\d+$',x) and re.search(r'\b%s = \(?(fn_0004dfc8|fn_00bc8110|fn_0004\w+|fn_0005\w+|fn_00bc[78]\w+)\('%x,body) for x in S0):
            for x in S0:
                if re.match(r'^v\d+$',x): body=re.sub(r'\b%s = [^;]+; ?'%x,'',body)
            body=re.sub(r'\breturn [^;]+;','return;',body); body=re.sub(r' ?return;\s*$','',body); ret='void'
            body=re.sub(r' ?else \{ *\}','',body); body=dol(loops(body))
    if os.environ.get('RL','1')=='1':
        import loops as rl
        b0=body
        try:
            body=rl.dce(body,ret=='void'); body=rl.rawloops(body); 
            if body!=b0: body=dol(loops(body))
        except Exception: body=b0
    # inline single-use temporaries into the next statement
    for _ in range(8):
        new=body
        for m in re.finditer(r'\b(t\d+) = ((?:fn|stub)_\w+)\(',body):
            j=close(body,m.end()-1)
            if body[j+1:j+3]!='; ': continue
            k=body.find('; ',j+3); k=len(body) if k<0 else k
            if len(re.findall(r'\b%s\b'%m[1],body))==2 and re.search(r'\b%s\b'%m[1],body[j+3:k]) and '{' not in body[j+3:k]:
                call=body[m.start(2):j+1]
                new=body[:m.start()]+re.sub(r'\b%s\b'%m[1],lambda _:call,body[j+3:k])+body[k:]; break
            if len(re.findall(r'\b%s\b'%m[1],body))==1:
                new=body[:m.start()]+body[m.start(2):]; break
        if new==body: break
        body=new
    while True:
        new=body
        for m in re.finditer(r'\b(t\d+) = ((?:fn|stub)_\w+)\(',body):
            j=close(body,m.end()-1); k=body.find('; ',j+3); k=len(body) if k<0 else k
            if body[j+1:j+3]!='; ': continue
            c=len(re.findall(r'\b%s\b'%m[1],body))
            if c==1: new=body[:m.start()]+body[m.start(2):]; break
            if c==2 and re.search(r'\b%s\b'%m[1],body[j+3:k]) and '{' not in body[j+3:k]:
                call=body[m.start(2):j+1]; new=body[:m.start()]+re.sub(r'\b%s\b'%m[1],lambda _:call,body[j+3:k])+body[k:]; break
        if new==body: break
        body=new
    body=re.sub(r'(fn_\w{8})_\d\(',r'\1(',body)
    # w / v / d
    vv=None
    if wpar:
        m=re.search(r'\b(v\d+) = %s->a404; '%wpar,body)
        while m: vv=m[1]; body=body.replace(m[0],'void* v = w->v; WW* d = (WW*)w; '); body=re.sub(r'\b%s\b'%vv,'v',body); m=re.search(r'\b(v\d+) = %s->a404; '%wpar,body)
        body=re.sub(r'\b%s->a404\b'%wpar,'w->v',body)
        def f(m):
            fn=m[1]; j=close(body,m.end()-1); return m[0]
        out='';i=0
        for m in re.finditer(r'\b((?:fn|stub)_\w+)\(%s\b'%wpar,body):
            out+=body[i:m.start()]+m[1]+'('+('d' if m[1][0]=='f' and isui(m[1]) else 'w'); i=m.end()
        body=out+body[i:]; body=re.sub(r'(?<![>.])\b%s\b'%wpar,'w',body)
    dv={}
    if not wpar:
        for m in re.finditer(r'\bfn_\w+\((\w+), (\w+)[,)]',body):
            f=m[0].split('(')[0]
            if isui(f) and m[1] in P[1:]:
                dv[m[1]]='WW* d'
                if m[2] in P[1:]: dv[m[2]]='void* v'
        for p,n in dv.items(): body=re.sub(r'(?<![>.])\b%s\b'%p,n.split()[-1],body)
    body=body.replace('CHP@','(char*)')
    s=P[0]; body=re.sub(r'(?<![>.])\b%s\b'%s,'s',body); fld={re.sub(r'^%s\b'%s,'s',k):v for k,v in fld.items()}
    body=re.sub(r'(?<=[(,=] )s \+ (\d+)|(?<=\()s \+ (\d+)',lambda m:'(char*)s + '+(m[1] or m[2]),body)
    for _ in range(8):
        m=re.search(r'\b(v\d+) = (s|v|d|w); ',body)
        ok=False
        for m in re.finditer(r'\b(v\d+) = (s|v|d|w); ',body):
            if len(re.findall(r'\b%s = '%m[1],body))==1:
                body=body.replace(m[0],'',1); body=re.sub(r'\b%s\b'%m[1],m[2],body); ok=True; break
        if not ok: break
    body=re.sub(r'(?<!\w)\(FIELD\((\w+), (s|v\d+|d|w), (\d+)\)\)',r'FIELD(\1, \2, \3)',body)
    body=re.sub(r'\bFIELD\((u8|s8|u16|s16|u32|int|float), s, (\d+)\)',lambda m:(fld.setdefault('s',{}).setdefault(int(m[2]),m[1]),'s->a%s'%m[2])[1] if m[1]==fld.get('s',{}).get(int(m[2]),m[1]) else m[0],body)
    body=re.sub(r'\(char\*\)(v\d+)(?= \+)',lambda m:m[1] if decl.get(m[1]) in('int','u32') else m[0],body)
    body=re.sub(r'\(char\*\)(?=fn_\w+\([^;]*\) \+ v\d+[,)])','',body)
    def dw(b):
        i=0
        while True:
            m=re.compile(r'if \(([^{};]+?) > 0\) \{ ((?:v\d+ = [^;{}]+; )+)do \{ ').search(b,i)
            if not m: return b
            j=m.end()-2; d=0
            for e in range(j,len(b)):
                d+=(b[e]=='{')-(b[e]=='}')
                if d==0: break
            q=re.match(r'\} while \((v\d+) > (v\d+)\); \}',b[e:])
            i=m.end()
            if not q: continue
            n,v=q[1],q[2]; x=b[j+1:e]; X=re.escape(m[1])
            a=re.sub(r'\b%s = (?:u16\(|u8\()?\(?%s\)?\)?; '%(n,X),'',m[2]); a2=a.replace('%s = 0; '%v,''); 
            y=re.sub(r'\b%s = (?:u16\(|u8\()?\(?%s\)?\)?; '%(n,X),'',x); y2=re.sub(r'\b%s = \(?%s \+ 1\)?; '%(v,v),'',y)
            if a2==a or y2==y or re.search(r'\b%s\b'%n,y2+a2) or re.search(r'\b%s = '%v,y2): continue
            b=b[:m.start()]+a2+'for (%s = 0; %s < %s; %s++) {'%(v,v,m[1],v)+y2+'}'+b[e+q.end():]
    body=dw(body)
    body=re.sub(r'\(char\*\)(s->a(\d+))\b(?!->|\[)',lambda m:m[1] if not fld.get('s',{}).get(int(m[2]),'u32').split('|')[0].endswith('*') and '|' not in fld.get('s',{}).get(int(m[2]),'u32') else m[0],body)
    body=re.sub(r'\(char\*\)(a\d+)\b(?!->|\[)',lambda m:m[1] if m[1] not in fld and re.search(r'\((?:u?\w\d+\()?%s\b|\(char\*\)%s'%(m[1],m[1]),body) and types.get(m[1],'') in('int','u32','short','u16','u8','') else m[0],body)
    body,BF=bits(body,fld)
    # abs(a ^ b) - 1 >> 31 : a == b
    for m in list(re.finditer(r'\b(v\d+) = \(?__builtin_abs\(([^;]*?)\)\)?;',body)):
        x=split(m[2].replace(' ^ ',','))
        if len(x)!=2: continue
        x=[re.sub(r'^\((s16|u16|u8)\((.*)\)\)$',r'\1(\2)',y) if y.count('(')==y.count(')') else re.sub(r'^\((?=\w+\()','',y) for y in x]
        aa,b=m[1],m[0]; n=body.replace(b,'%s = %s == %s;'%(aa,x[0],x[1]))
        n=re.sub(r'\(\(\(%s \+ -1\) >> 31\) \^ 0x1\) & 0x1'%aa,'!'+aa,n); n=re.sub(r'\(\(%s \+ -1\) >> 31\) & 0x1'%aa,aa,n)
        if not re.search(r'\b%s \+ -1'%aa,n) and n.count('!'+aa)+n.count(aa+')')>0: body=n; decl[aa]='bool'
    i=0
    while True:
        m=re.compile(r'\(__builtin_abs\(').search(body,i)
        if not m: break
        j=close(body,m.end()-1); k=re.match(r' \+ -1\) >> 31',body[j+1:]); i=m.end()
        x=split(body[m.end():j].replace(' ^ ',','))
        if not k or len(x)!=2: continue
        e=j+1+k.end(); st0=m.start(); z=re.match(r'\) \^ 0x1\) & 0x1',body[e:]); y=re.match(r'\) & 0x1',body[e:])
        if z and body[st0-2:st0]=='((': body=body[:st0-2]+'%s != %s'%tuple(x)+body[e+z.end():]
        elif y and body[st0-1]=='(': body=body[:st0-1]+'%s == %s'%tuple(x)+body[e+y.end():]
        else: body=body[:st0]+'%s == %s'%tuple(x)+body[e:]
    # structs
    if wpar and set(fld.get(wpar,{}))-{404}: WX=wpar
    else: WX=None
    def stname(p):
        if p in dv: return 'WW' if 'WW' in dv[p] else 'VV'
        if p==wpar: return 'W'
        return 'S'+''.join(re.findall(r'(\d+)(?=->|$)',p)) if p!='s' else 'S'
    out=[];OV=[];BX=[]
    ptr={k for k in fld if '->' in k}
    for p in ptr:
        b,o=p.rsplit('->a',1); fld.setdefault(b,{})[int(o)]=stname(p)+'*'
    for p in sorted(fld,key=lambda x:-x.count('->')):
        if p==wpar and not WX: continue
        if p==WX: fld[p][404]='void*'
        virt=types.get((P[0] if p=='s' else p)+'v') or []
        if not virt and p=='s' and re.search(r'\bs->vf\d',body): virt=[]
        x='struct %s { '%stname(p)+' '.join(v.strip() for v in virt)+(' ' if virt else ''); o=4 if virt else 0
        SZ={'vec':16,'vector float':16,'u8':1,'s8':1,'char':1,'bool':1,'u16':2,'s16':2,'short':2,'u64':8,'s64':8,'double':8}
        for k in sorted(fld[p]):
            ty=fld[p][k]; ar=''
            if '|' in ty: ty,ar=ty.split('|')
            z=4 if ty.endswith('*') else SZ.get(ty,4)
            if k<o: OV.append((p,k,ty))
            if k<o: x+='/* overlap %d %s */ '%(k,ty); continue
            if k>o: x+='char z%d[%d]; '%(o,k-o)
            if p=='s' and k in BF and z==4: x+='union { u32 a%d; BITS b%d; }; '%(k,k); BX.append(1)
            else: x+='%s a%d%s; '%(ty,k,ar)
            o=k+z*(int(ar[1:-1],0) if ar else 1)
        out.append((x+'};') if p!=wpar else x.replace(' a404;',' v;')+'};')
    for q,k,ty in OV:
        q=dv[q].split()[-1] if q in dv else 'w' if q==wpar else q
        body=re.sub(r'(?<![\w>])%s->a%d\b'%(re.escape(q),k),'FIELD(%s, %s, %d)'%(ty,q,k),body)
    for q in dv: body=body.replace(q+'->',dv[q].split()[-1]+'->')
    m=re.search(r'void\* v = w->v; WW\* d = \(WW\*\)w; ',body)
    if m:
        q=re.search(r'\([vd], |, [vd]\b',body[:m.start()])
        if q:
            k=body.rfind('{',0,q.start()); k=k+2 if k>=0 else 0
            body=body[:m.start()]+body[m.end():]; body=body[:k]+m[0]+body[k:]
    elif wpar and re.search(r'\b\w+\(d\b',body): body=('void* v = w->v; ' if re.search(r'\bv\b',body) else '')+'WW* d = (WW*)w; '+body
    body=re.sub(r'\b(fn_\w{8})\(s, ',lambda m:m[1]+'((WW*)s, ' if m[1] in API else m[0],body)
    def undecl(b,n):
        st=[False]
        for z in re.finditer(r'[{}]|WW\* d = |void\* v = |(?<![\w>.*])[dv]\b',b):
            q=z[0]
            if q=='{': st.append(st[-1])
            elif q=='}':
                if len(st)>1: st.pop()
            elif q.endswith(' = '):
                if q[-4]==n: st[-1]=True
            elif q==n and not st[-1]: return True
        return False
    if wpar:
        if undecl(body,'v'): body=re.sub(r'(?<=[{;] )void\* v = w->v; |^void\* v = w->v; ','v = w->v; ',body); body='void* v; '+body
        if undecl(body,'d'): body='WW* d = (WW*)w; '+body.replace('WW* d = (WW*)w; ','')
    body=re.sub(r'(?<![\w>.)*])s \+ ','(char*)s + ',body)
    # calls with extra arguments
    cn={}
    for m in re.finditer(r'\b((?:fn|stub)_\w+)\(',body): cn.setdefault(m[1],set()).add(len(split(body[m.end():close(body,m.end()-1)])))
    for f,ns in cn.items():
        if len(ns)>1:
            i=0
            while True:
                m=re.compile(r'\b%s\('%f).search(body,i)
                if not m: break
                j=close(body,m.end()-1); q=split(body[m.end():j])[:min(ns)]; body=body[:m.end()]+', '.join(q)+body[j:]; i=m.end()
    # prototypes from the calls
    calls={}
    for m in re.finditer(r'\b((?:fn|stub)_\w+)\(',body):
        calls.setdefault(m[1],[]).append(split(body[m.end():close(body,m.end()-1)]))
    pr=[];st=[];PT={}
    for f,cs in calls.items():
        r,ty=proto.get(f) or proto.get(f+'_2') or ('int',[])
        n=max(len(c) for c in cs); ty=(ty+['int']*n)[:n]; ty=[x if x!='void*' else None for x in ty]
        for i in range(n):
            xs={c[i] for c in cs if len(c)>i}
            nc=[x for x in xs if not re.match(r'^-?\d+$',x)]
            if nc and all(x.startswith('s16(') for x in nc): ty[i]='short'
            elif nc and all(x.startswith('u16(') for x in nc): ty[i]='u16'
            elif nc and all(x.startswith('u8(') for x in nc): ty[i]='u8'
            elif any(re.match(r'(s16|u16|u8)\(',x) for x in xs): ty[i]='int'
            elif 'd' in xs: ty[i]='WW*'
            elif 'v' in xs: ty[i]='void*'
            elif 'w' in xs: ty[i]='W*'
            elif 's' in xs: ty[i]='S*'
            elif xs=={'s'}: ty[i]='S*'
            elif xs=={'w'}: ty[i]='W*'
            elif xs=={'d'}: ty[i]='WW*'
            elif xs=={'v'}: ty[i]='void*'
            elif all(re.match(r'^-?[\d.]+f$',x) for x in xs): ty[i]='float'
            elif all(re.match(r'^-?\d+$',x) for x in xs) and ty[i] is None: ty[i]='int'
            elif ty[i] is None: ty[i]='void*' if any(re.match(r'^(&|g_|\(char\*\)s \+)',x) for x in xs) else 'u32'
        if f in API: r,ty=API[f][0],list(API[f][1:])
        if r=='void*' and isui(f): r='u32'
        if r=='void' and re.search(r'[=(,] ?%s\('%f,body): r='int'
        PT[f]=ty
        if f.startswith('stub'):
            if r=='void': st.append('static void __attribute__((noinline)) %s(%s) { __asm__ volatile ("" : : %s); }'%(f,', '.join('%s p%d'%x[::-1] for x in enumerate(ty)),', '.join('"%s"(p%d)'%('f' if x=='float' else 'r',i) for i,x in enumerate(ty))))
            else: st.append('static %s __attribute__((noinline)) %s(%s) { %s r; __asm__ volatile ("" : "=%s"(r) : %s); return r; }'%(r,f,', '.join('%s p%d'%x[::-1] for x in enumerate(ty)),r,'f' if r=='float' else 'r',', '.join('"%s"(p%d)'%('f' if x=='float' else 'r',i) for i,x in enumerate(ty))))
        else: pr.append('%s %s(%s);'%(r,f,', '.join(ty)))
    gl=[]; 
    for ty,g,ar in ext:
        if re.search(r'\b%s\b'%g,body): gl.append('extern %s %s%s;'%(ty,g,ar or ''))
    gs=[]
    need=[x[0].strip('*') for x in ext if x[0].startswith(U)]+[z.split('|')[0].strip('*') for q in fld.values() for z in q.values() if z.startswith(U)]+[types[q].strip('*') for q in P[1:] if types[q].startswith(U) and q!=wpar and q not in dv]; k=0
    while k<len(need):
        for x in re.findall(r'\b(unk_\w+)\b',sd.get(need[k],'')):
            if x not in need: need.append(x)
        k+=1
    for x in need:
        if x in sd: gs.append('struct %s;'%x)
    for x in need:
        if x in sd: gs.append('struct %s { %s };'%(x,re.sub(r'\s+',' ',sd[x]).strip()))
    for x in sorted(vc):
        m=re.search(r'^(?:struct|class) %s \{.*?^\};'%x,t,re.M|re.S)
        if m: gs.append(re.sub(r'\s+',' ',m[0]).replace('{ ','{ ',1))
    if U+'l' in sd and re.search(r'\bl\b',body): gs.append('struct %s { %s };'%(U+'l',re.sub(r'\s+',' ',sd[U+'l']).strip()))
    if cast:
        i=0
        while True:
            m=re.compile(r'\b((?:fn|stub)_\w+)\(').search(body,i)
            if not m: break
            j=close(body,m.end()-1); q=split(body[m.end():j]); T=PT.get(m[1],[])
            q=[x if k>=len(T) or T[k] in('float','bool') or x in('s','w','d','v') or x=='0' or not T[k].endswith('*') and re.match(r'^-?[\d.]+f?$|^(s16|u16|u8)\(',x) else '(%s)(%s)'%(T[k],x) for k,x in enumerate(q)]
            body=body[:m.end()]+', '.join(q)+body[j:]; i=m.end()
        VT={}
        for x in vc:
            m=re.search(r'^(?:struct|class) %s \{.*?^\};'%x,t,re.M|re.S)
            if m:
                for q in re.finditer(r'virtual [\w ]+?\** ?(vf\w+)\(([^)]*)\)',m[0]): VT[(x,q[1])]=[re.sub(r'\s*\bp\d+$','',z) for z in split(q[2]) if z!='void']
        i=0
        while True:
            m=re.compile(r'VC<(\w+),[^<>]+>->(vf\w+)\(').search(body,i)
            if not m: break
            j=close(body,m.end()-1); q=split(body[m.end():j]); T=VT.get((m[1],m[2]),[])
            q=[x if k>=len(T) or T[k] in('float','bool') or x=='0' else '(%s)(%s)'%(T[k],x) for k,x in enumerate(q)]
            body=body[:m.end()]+', '.join(q)+body[j:]; i=m.end()
        if ret.endswith('*'): body=re.sub(r'\breturn ([^;]+);',lambda m:m[0] if m[1]=='0' else 'return (%s)(%s);'%(ret,m[1]),body)
        def asg(m):
            t=decl.get(m[1]); return '%s = (%s)(%s);'%(m[1],t,m[2]) if t and t!='float' else m[0]
        body=re.sub(r'\b(v\d+|t\d+) = ([^;]+);',asg,body)
        def asf(m):
            b,o=m[1].rsplit('->a',1); t=fld.get(b,{}).get(int(o)); return '%s = (%s)(%s);'%(m[1],t.split('|')[0],m[2]) if t and t!='float' else m[0]
        body=re.sub(r'\b(s(?:->a\d+)+) = ([^;=]+);',asf,body)
    body=re.sub(r'VC<(\w+),([^<>]+)>->',r'((\1*)\2)->',body)
    loc=[(ty,x) for x,ty in decl.items() if re.search(r'\b%s\b'%x,body)]
    bd=''
    iv=set(re.findall(r'\b(v\d+) = (?:\(int\)\()?\1 \+ 1\b',body))|set(re.findall(r'\b(v\d+)\+\+',body))
    for ty,x in loc: bd+='%s %s; '%('LT' if x in iv and ty=='int' else ty,x)
    bd+=' '.join(arr)+(' ' if arr else '')
    IX=''
    if iv:
        body=re.sub(r'(?<![\w>)])(%s) \+ (?=fn_)'%'|'.join(iv),r'IX\1 + ',body)
        body=re.sub(r'\b(fn_(?:00048e64|00bc8c70)\([^()]*(?:\([^()]*\)[^()]*)*\)) \+ (%s)\b'%'|'.join(iv),r'\1 + IX\2',body)
        body=re.sub(r'IX(v\d+)',r'IX(\1)',body)
        if 'IX(' in body: IX='@{#define IX(i) i\n@|#define IX(i) (int)i\n@}'
        if 'IX(' in body: pr=[re.sub(r'^u32 (fn_(?:00048e64|00bc8c70)\()',r'@{u32@|s64@} \1',x) for x in pr]
    LTT='@{typedef int LT;@|typedef s64 LT;@} ' if ' LT ' in ' '+bd else ''
    names={P[0]:'S* s'}
    if wpar: names[wpar]='W* w'
    names.update(dv)
    for p in P[1:]:
        if p in fld and p not in names: types[p]=stname(p)+'*'
    for p in P[1:]:
        if p in names: continue
        u=len(re.findall(r'(?<![>.])\b%s\b'%p,body))
        for c,t in (('s16','short'),('u16','u16'),('u8','u8')):
            n=len(re.findall(r'\b%s\(%s\)'%(c,p),body))
            if u and n==u: names[p]='%s %s'%(t,p); body=re.sub(r'(?<!\w)\(%s\(%s\)\)|\b%s\(%s\)'%(c,p,c,p),p,body)
    pl=', '.join(names.get(p,'%s %s'%(types[p],p)) for p in P)
    body=re.sub(r'\((\w+) & 0xffff\)',r'(u16)\1',body)
    o='// for: '+a+'\n// flags: -O2\n//BODY\n// game\n#include "wkc2.h"\n'+('@{struct WW;@|#define WW W\n@} ' if wpar and 'WW*' in ' '.join(pr) else 'struct WW; ')+LTT+('\n'+IX if IX else '')+('@{typedef u32 BT;@|typedef bool BT;@} struct BITS { '+' '.join('BT b%d : 1;'%k for k in range(31,-1,-1))+' }; ' if BX else '')+('struct W; ' if WX else 'struct W { char z[404]; void* v; }; ')
    if s not in fld and 's' not in fld: o+='struct S { int z; }; '
    o+=''+' '.join('struct %s;'%stname(p) for p in fld if p!=wpar)+' '+' '.join(x for x in gs if '{' not in x)+' '+' '.join(out)+'\n'+' '.join(x for x in gs if '{' in x)+' '+' '.join(gl)+'\nextern "C" {\n'+' '.join(pr)+'\n'+' '.join(st)+'\n%s fn_@A(%s) { %s%s }\n}\n'%(ret,pl,bd,body)
    open('build/menu/src/%s.cpp'%a,'w').write(post(o))
    if not quiet: print('== '+a); print(o[o.index('struct WW'):])
if __name__=='__main__':
    for a in sys.argv[1:]: conv(a)
