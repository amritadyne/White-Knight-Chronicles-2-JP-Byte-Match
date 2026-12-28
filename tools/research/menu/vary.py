# vary.py OUTDIR FILE...: greedy search over source forms and flags of a template; solved ones go to build/try/ti/done
import sys,re,os,subprocess
from concurrent.futures import ThreadPoolExecutor
import threading
FL='-fno-ivopts -fno-tree-loop-optimize -fno-tree-dominator-opts -fno-tree-copyrename -fno-tree-pre -fno-gcse -fno-strict-aliasing -fno-tree-dce -fno-loop-optimize -fno-tree-sink -fno-tree-ter -fno-tree-fre -fno-tree-lrs -fno-tree-ch -fno-schedule-insns -fno-regmove -fno-if-conversion -fno-rerun-loop-opt -fno-tree-copy-prop -fno-guess-branch-probability -fno-cse-follow-jumps -fno-cse-skip-blocks -fno-tree-store-copy-prop -fno-reorder-blocks -fno-crossjumping -fno-optimize-sibling-calls -fforce-addr'.split()
cnt=[0]; lk=threading.Lock(); D='build/menu/vary_%d'%os.getpid(); os.makedirs(D,exist_ok=True)
def score(s):
    import fast
    with lk: cnt[0]+=1
    t=fast.run(s)
    if re.search(r' 1/1 match',t): return 0.0,t
    m=re.search(r'/([01]\.\d{3})',t)
    return (float(m[1]) if m and ' error' not in t else 9.0),t
def resolve(s):
    if '@{' not in s: return s
    x,t=score(s); m=re.search(r"best \[\('[\d.]+', '[\d.]+', \(([\d, ]*)\)",t)
    k=[int(z) for z in m[1].split(',') if z.strip()] if m else []
    i=[0]
    def f(m):
        a=m[1].split('@|'); j=k[i[0]] if i[0]<len(k) else 0; i[0]+=1; return a[j]
    return re.sub(r'@\{(.*?)@\}',f,s,flags=re.S)
def brace(b,j):
    d=0
    for e in range(j,len(b)):
        d+=(b[e]=='{')-(b[e]=='}')
        if d==0: return e
def stm(t):
    # split a block's text into statements (compound ones whole)
    r=[];c='';d=0;p=0
    for ch in t:
        c+=ch
        if ch=='(': p+=1
        if ch==')': p-=1
        if ch=='{': d+=1
        if ch=='}':
            d-=1
            if d==0: r.append(c.strip()); c=''
        if ch==';' and d==0 and p==0: r.append(c.strip()); c=''
    if c.strip(): r.append(c.strip())
    o=[]
    for x in r:
        if x.startswith('else') and o: o[-1]+=' '+x
        else: o.append(x)
    return o
def merges(s):
    out=[]; k=s.index('fn_@A('); a=s.index('{',k)
    for m in re.finditer(r'\bif \(',s[a:]):
        i=a+m.start(); j=s.index('{',i) if '{' in s[i:] else -1
        # condition end
        d=0
        for e in range(i+3,len(s)):
            d+=(s[e]=='(')-(s[e]==')')
            if d==0: break
        if s[e+1:e+3]!=' {': continue
        c=brace(s,e+2)
        # enclosing block end
        d=0
        for z in range(c+1,len(s)):
            if s[z]=='{': d+=1
            if s[z]=='}':
                if d==0: break
                d-=1
        P=stm(s[e+3:c]); q=s[c+1:z]; el=q.lstrip().startswith('else {')
        if el:
            f=brace(s,s.index('{',c+1)); Q=stm(s[s.index('{',c+1)+1:f]); R=s[f+1:z]
        else: Q=stm(q); R=''
        if not P or not Q: continue
        ret=''
        if not el:
            if P[-1].startswith('return'):
                if P[-1]=='return;' and Q[-1]!='return;': P=P[:-1]
                elif P[-1]!=Q[-1]: continue
            else: continue
        n=0
        while n<len(P) and n<len(Q) and P[-1-n]==Q[-1-n]: n+=1
        if n<2 and not (n==1 and not el and len(P)>1): continue
        T=P[len(P)-n:]; P=P[:len(P)-n]; Q=Q[:len(Q)-n]; C=s[i+3:e+1]
        if P: x='if '+C+' { '+' '.join(P)+' }'+(' else { '+' '.join(Q)+' }' if Q else '')
        else: x='if (!'+C+') { '+' '.join(Q)+' }' if Q else ''
        out.append(('merge%d'%len(out),s[:i]+x+' '+' '.join(T)+R+' '+s[(z):]))
    return out
def guards(s):
    V=[]
    def add(n,x): V.append((n,x))
    # guards: two with the same return joined, one turned round over the rest of its block
    def cond(i):
        d=0
        for e in range(i,len(s)):
            d+=(s[e]=='(')-(s[e]==')')
            if d==0: return e
    ng=0
    for m in list(re.finditer(r'\bif \(',s))[:60]:
        a=m.end()-1; e=cond(a); q=re.match(r' \{ (return[^;{}]*;) \} ',s[e+1:])
        if not q or ng>8: continue
        C=s[a+1:e]; k=e+1+q.end(); w=re.match(r'if \(',s[k:])
        if w:
            a2=k+3; e2=cond(a2); q2=re.match(r' \{ (return[^;{}]*;) \} ',s[e2+1:])
            if q2 and q2[1]==q[1]: add('or%d'%a,s[:a]+'(('+C+') || ('+s[a2+1:e2]+'))'+s[e2+1:]); ng+=1
        d=0
        for z in range(k,len(s)):
            d+=(s[z]=='{')-(s[z]=='}')
            if d<0: break
        r=s[z+1:].lstrip()
        if r.startswith(q[1]) or (q[1]=='return;' and re.match(r'^(\} ?)*\n',r)): add('gi%d'%a,s[:a]+'(!('+C+')) { '+s[k:z]+'} '+s[z:]); ng+=1
    return V
def forms(s):
    V=[]
    def add(n,x):
        if x!=s: V.append((n,x))
    try: V+=merges(s)
    except Exception: pass
    # a counter stepped at the end of a for loop, written from the loop variable
    for m in re.finditer(r'\bfor \((v\d+) = (?:\(int\)\(0\)|0); ',s):
        try: j=s.index('{',m.end()); e=brace(s,j)
        except Exception: continue
        b=s[j:e]
        for q in re.finditer(r'\b(v\d+) = (?:\(\w+\**\))?\(?(?:\(char\*\))?\1 \+ (\d+)\)?; ?$',b.rstrip()+' '):
            X=q[1]; ini=list(re.finditer(r'\b%s = ([^;{}]+); '%X,s[:m.start()]))
            if len(ini)!=1 or len(re.findall(r'\b%s = '%X,s))!=2 or re.search(r'\b%s\b'%X,s[e:]): continue
            I=ini[0]; I0=re.sub(r'^\((?:int|u32|void\*)\)','',I[1]); st=q[2]
            for nm,ex in (('a','((char*)(%s) + %s * %s)'%(I0,m[1],st)),('b','(%s + %s * %s)'%(I0,m[1],st)),('c','(%s * %s)'%(m[1],st) if I0 in('0','(0)') else '')):
                if ex: add('iv%s%s'%(nm,X),(s[:I.start()]+s[I.end():m.start()]+s[m.start():j]+re.sub(r'\b%s\b'%X,lambda _:ex,b[:q.start()])+s[e:]))
    # zero stores: a pointer field, another order
    Z=sorted(set(re.findall(r'\bs->(a\d+) = (?:\(\w+\**\))?\(?0\)?;',s)))
    ps=[z for z in Z if re.search(r'\bu32 %s;'%z,s)]
    def pz(x,k): return re.sub(r'(s->%s = )(?:\(u32\)\(0\)|0);'%k,r'\g<1>0.0f;',re.sub(r'\bu32 %s;'%k,'float %s;'%k,x))
    ps=[z for z in ps if len(re.findall(r'\b%s\b'%z,s))==2+0*len(ps) or all(re.search(r'\b%s = (\(u32\)\(0\)|0);'%z,s[m.start():m.start()+len(z)+12]) for m in re.finditer(r'(?<=s->)%s\b'%z,s))][:7]
    for a in range(len(ps)):
        add('f'+ps[a],pz(s,ps[a]))
        for b in range(a+1,len(ps)): add('f'+ps[a]+ps[b],pz(pz(s,ps[a]),ps[b]))
    for m in re.finditer(r'(?:s->a\d+ = (?:\(\w+\)\()?[-\d.f]+\)?; ){2,}',s):
        q=re.findall(r's->a\d+ = [^;]*; ',m[0]); o=sorted(q,key=lambda x:int(re.match(r's->a(\d+)',x)[1]))
        for nm,z in (('so',o),('sr',o[::-1])): add(nm+str(m.start()),s[:m.start()]+''.join(z)+s[m.end():])
        if len(q)<6:
            for a in range(len(q)-1): z=q[:]; z[a],z[a+1]=z[a+1],z[a]; add('sw%d_%d'%(m.start(),a),s[:m.start()]+''.join(z)+s[m.end():])
    # this copied by an inlined member
    for m in list(re.finditer(r'(?<=[ (])([^;{}]+;) (s->a\d+ = [^;]+;) ',s))[:0]: pass
    m=re.search(r'return (v\d+); \}\n?\}?\s*$',s)
    if m and re.search(r'\b%s = -?\d+;'%m[1],s): V.append(('retc',re.sub(r'\b%s = (-?\d+);'%m[1],r'return \1;',s)))
    m=re.search(r'(fn_@A\([^{]*\{ (?:[\w*]+ [\w\[\]]+(?: __attribute__\(\(.*?\)\))?; )*)if \((\w+) != 0\) \{ (.*) \} (return -?\d+; |)\}(\n\}\s*)$',s,re.S)
    if m and brace(s,s.index('{',m.end(1)))==m.end(3)+1: V.append(('early',s[:m.start()]+m[1]+'if (%s == 0) %s '%(m[2],m[4].strip() or 'return;')+m[3]+' '+(m[4] if not re.search(r'return -?\w+;$',m[3]) else '')+'}'+m[5]))
    m=re.search(r'([^;{}]+; )(void\* v = w->v; WW\* d = \(WW\*\)w; )',s)
    if m and 'char z' not in m[1]: V.append(('vdup',s[:m.start()]+m[2]+m[1]+s[m.end():]))
    def add(n,x):
        if x!=s: V.append((n,x))
    def sw(n,a,b): add(n,s.replace(a,b)); add(n+"'",s.replace(b,a))
    sw('ix','#define IX(i) i\n','#define IX(i) (int)i\n')
    add('ret64',re.sub(r'\bu32 (fn_(?:00048e64|00bc8c70)\()',r's64 \1',s)); add('ret32',re.sub(r'\bs64 (fn_(?:00048e64|00bc8c70)\()',r'u32 \1',s)); add('reti',re.sub(r'\bu32 (fn_(?:00048e64|00bc8c70)\()',r'int \1',s))
    sw('lt','typedef int LT;','typedef s64 LT;'); add('ltu',s.replace('typedef s64 LT;','typedef u32 LT;')); add('ltu64',s.replace('typedef s64 LT;','typedef u64 LT;'))
    for x in re.findall(r'\bLT (v\d+);',s): add('int '+x,s.replace('LT %s;'%x,'int %s;'%x)); add('s64 '+x,s.replace('LT %s;'%x,'s64 %s;'%x))
    sw('ww','struct WW;','#define WW W\n')
    sw('vd','void* v = w->v; WW* d = (WW*)w;','WW* d = (WW*)w; void* v = w->v;')
    add('bi',s.replace('int, bool)','int, int)')); add('b8',s.replace('int, bool)','int, u8)'))
    for x in sorted(set(re.findall(r'\bint (t\d+|v\d+);',s)))[:12]: add('u:'+x,s.replace('int %s;'%x,'u32 %s;'%x)); add('l:'+x,s.replace('int %s;'%x,'s64 %s;'%x))
    add('ulocal',re.sub(r'\bint (v\d+|t\d+);',r'u32 \1;',s)); add('ilocal',re.sub(r'\bu32 (v\d+|t\d+);',r'int \1;',s))
    add('shorti',re.sub(r'(?<=, )short(?=[,)])','int',s)); add('u16i',re.sub(r'(?<=, )u16(?=[,)])','int',s))
    add('u32int',re.sub(r'(\b(?:fn|stub)_\w{8}\([^;{]*?\bu32\b[^;{]*?\)(?= [;{]|;))',lambda m:m[1].replace('u32','int'),s))
    add('nocast',re.sub(r'\((?:u32|int|void\*|WW\*)\)\((?=[\w(])','(',s))
    q=dict((x,1) for x in re.search(r'// flags: (.*)',s)[1].split())
    for x in FL:
        if x in q: add('no '+x,s.replace(' '+x,''))
        else: add(x,re.sub(r'(// flags: .*)',r'\1 '+x,s,count=1))
    add('ish',re.sub(r'\bs16\((v\d+) (<<|\*) ',r's16((int)\1 \2 ',s))
    A=r'(?:\(char\*\))?(s->a\d+)'
    add('fa1',re.sub(A+r' \+ (?:IX\()?(v\d+)\)?(?=[),])',r'\2 + \1',s)); add('fa2',re.sub(A+r' \+ (?:IX\()?(v\d+)\)?(?=[),])',r'(int)\2 + \1',s)); add('fa3',re.sub(A+r' \+ (v\d+)(?=[),])',r'(int)\1 + \2',s))
    add('fb1',re.sub(r'(?:\(int\)|\(char\*\))?\b(v\d+) \+ (s->a\d+)(?=[),])',r'\2 + \1',s))
    W=list(re.finditer(r'(?<=[(,])( ?)w(?=[,)])',s)); W=[m for m in W if re.search(r'\bfn_\w{8}\((?:[^()]|\([^()]*\))*$',s[max(0,m.start()-160):m.start()])]
    if W:
        x=s
        for m in W[::-1]: x=x[:m.start()]+m[1]+'(W*)d'+x[m.end():]
        add('wd',x)
    vs=[m for m in re.finditer(r'(?:s->a\d+ = \(vec\)\([^;]*; ){1,}',s)]
    if vs:
        m=vs[0]; ns=[int(k) for k in re.findall(r's->a(\d+) = \(vec\)',m[0])]; n0=min(ns)
        add('vp',s[:m.start()]+re.sub(r's->a(\d+) = ',lambda k:'((vec*)((char*)s + %d))[%d] = '%(n0,(int(k[1])-n0)//16),m[0])+s[m.end():])
        add('vq',s[:m.start()]+'vec* vp = (vec*)((char*)s + %d); '%n0+re.sub(r's->a(\d+) = ',lambda k:'vp[%d] = '%((int(k[1])-n0)//16),m[0])+s[m.end():])
    for m in list(re.finditer(r'\b(v\d+) = ([\w>-]+) == ([\w>-]+);',s))[:3]: add('eq'+m[1],s.replace(m[0],'%s = %s == %s;'%(m[1],m[3],m[2])))
    m=re.search(r'^(\w[\w ]*\**) fn_@A\(',s,re.M)
    if m and m[1]!='void':
        vz=(s[:m.start()]+'void'+s[m.end(1):m.end()]+re.sub(r'\breturn ([^;]+);',lambda k:(k[1]+'; ' if re.search(r'\b(fn|stub)_\w+\(|->vf',k[1]) else '')+'return;',s[m.end():]))
        for x in set(re.findall(r'\b([vt]\d+) = ',vz)):
            if len(re.findall(r'\b%s\b'%x,vz))==1+len(re.findall(r'\b%s = '%x,vz)):
                vz=re.sub(r'\b%s = ([^;]+);'%x,lambda k:re.sub(r'^\((?:int|u32|void\*|char\*|bool|short|u16|u8)\)\((.*)\)$',r'\1',k[1])+';' if '(' in k[1] and re.search(r'\b(fn|stub)_',k[1]) else '',vz)
        vz=re.sub(r'\bint (fn_0004dfc8|fn_00bc8110|fn_0004e738|fn_00bc86b0)\(',r'void \1(',vz); add('void',vz); add('void+',re.sub(r' return; \}\n',' }\n',vz))
        for t in ('int','u32','bool','u8','u64'):
            if t!=m[1]: add('ret'+t,s[:m.start()]+t+s[m.end(1):])
    # a last argument that is only a leftover register
    for f in sorted(set(re.findall(r'\b((?:fn)_\w{8})\((?=[^;{}]*(?:&g_|&l\b|s->|[(,] ?[a-z]\w*\)))',s))):
        cs=[]
        for m in re.finditer(r'\b%s\('%f,s):
            d=0
            for e in range(m.end()-1,len(s)):
                d+=(s[e]=='(')-(s[e]==')')
                if d==0: break
            cs.append((m.end(),e))
        x=s; ok=True
        for a,e in cs[::-1]:
            d=0; k=-1
            for i in range(a,e):
                d+=(s[i]=='(')-(s[i]==')')
                if s[i]==',' and d==0: k=i
            if k<0: ok=False; break
            x=x[:k]+x[e:]
        if ok and len(cs)>1 and any(not re.match(r'^ ?-?[\d.]+f?$',s[a:e].rsplit(',',1)[-1]) for a,e in cs[1:]): add('drop '+f,x)
    # a 64-bit result handed on without an extension
    for m in list(re.finditer(r'\b([vt]\d+) = (?:\(\w+\)\()?((?:fn|stub)_\w+)\(',s))[:14]:
        x,F=m[1],m[2]
        if len(re.findall(r'\b%s = '%x,s))!=1: continue
        for T in ('s64',):
            y=re.sub(r'\b(int|u32|char\*|void\*) (%s;)'%x,T+r' \2',s); y=re.sub(r'\b(?:int|u32) (?=(?:__attribute__\(\(noinline\)\) )?%s\()'%F,T+' ',y,count=1)
            y=re.sub(r'\b%s = \((?:int|u32)\)\('%x,'%s = ('%x,y)
            pos={}
            for q in re.finditer(r'\b((?:fn|stub)_\w+)\(',y[y.index('fn_@A('):]):
                a=y.index('fn_@A(')+q.end(); d=1; k=0; st=a
                for e in range(a,len(y)):
                    c=y[e]; d+=(c=='(')-(c==')')
                    if d==0 or (c==',' and d==1):
                        if re.sub(r'\((?:int|u32)\)|[() ]','',y[st:e])==x: pos.setdefault(q[1],set()).add(k)
                        k+=1; st=e+1
                    if d==0: break
            for g,ks in pos.items():
                z=re.search(r'\b%s\(([^()]*)\)(?=;| \{)'%g,y[:y.index('fn_@A(')])
                if not z: continue
                A=z[1].split(',')
                for k in ks:
                    if k<len(A): A[k]=re.sub(r'\b(int|u32)\b',T,A[k])
                y=y[:z.start(1)]+','.join(A)+y[z.end(1):]
            y=re.sub(r'\((?:int|u32)\)\(%s\)'%x,x,y); add('L:'+x,y)
    for m in list(re.finditer(r'(?<=[(,&|=] )?\b((?:\(\w+\))?[a-z]\w*(?:->\w+)*) (==|!=) ((?:\(\w+\))?[a-z]\w*(?:->\w+)*)\b(?!\()',s))[:6]:
        add('cf%d'%m.start(),s[:m.start()]+'%s %s %s'%(m[3],m[2],m[1])+s[m.end():]); add('cg%d'%m.start(),s[:m.start()]+'(int)%s %s %s'%(m[1],m[2],m[3])+s[m.end():]); add('ch%d'%m.start(),s[:m.start()]+'%s %s (int)%s'%(m[3],m[2],m[1])+s[m.end():])
    G=guards(s); V+=G
    for n,y in G[:5]:
        if n[:2]=='or': V+=[(n+'&'+a,b) for a,b in guards(y) if a[:2]=='gi']
    D0='void* v = w->v; WW* d = (WW*)w; '
    if s.count(D0)==1:
        h=re.search(r'fn_@A\([^{]*\{ *((?:[\w*]+ [\w\[\]]+(?: __attribute__\(\(.*?\)\))?; )*)',s)
        t=s.replace(D0,'')
        add('vtop',t[:h.end()]+D0+t[h.end():])
        for nm,D1 in (('vt2','void* v = w->v; '),('vt3','WW* d = (WW*)w; ')): t=s.replace(D1,''); add(nm,t[:h.end()]+D1+t[h.end():])
        q=s.index(D0); k=s.rfind('{ ',0,q)+2
        t=s.replace(D0,'')
        if k<q: add('vblk',t[:k]+D0+t[k:])
    for m in list(re.finditer(r'(?<![\w.>])(\w+) == (s16\((?:[^()]|\([^()]*\))*\)|s->\w+)(?=[;,)])',s))[:8]:
        add('cs%d'%m.start(),s[:m.start()]+m[2]+' == '+m[1]+s[m.end():]); add('ct%d'%m.start(),s[:m.start()]+'(int)'+m[1]+' == '+m[2]+s[m.end():]); add('cu%d'%m.start(),s[:m.start()]+m[2]+' == (int)'+m[1]+s[m.end():])
    t=re.sub(r's16\((v\d+) << (\d+)\)',lambda m:'s16((int)%s * %d)'%(m[1],1<<int(m[2])),s)
    if t!=s: add('ishl',t)
    try:
        import pad,adall,absx,fld,arr,zf,pw
        for n_,t_ in pw.forms(s): add(n_,t_)
        for n_,t_ in zf.forms(s,re.search(r'// for: (\w+)',s)[1]): add(n_,t_)
        for n_,t_ in arr.forms(s): add(n_,t_)
        for n_,t_ in fld.forms(s): add(n_,t_)
        for n_,t_ in pad.forms(s):
            if '+b' not in n_ or n_=='bm+b': add('P'+n_,t_)
        a_=re.search(r'// for: (\w+)',s)[1]
        if 'ad(u32 i' not in s:
            for n_,t_ in adall.forms(s,a_): add(n_,t_)
        t_=absx.oneexit(absx.absx(s))
        if t_!=s: add('exit1',t_)
    except Exception as e_: pass
    t=re.sub(r'(\w+)->b(\d+)\.b(\d+) = 0;',lambda m:'%s->a%s &= ~%d;'%(m[1],m[2],1<<int(m[3])),s)
    if t!=s: add('clrw',t)
    t2=re.sub(r'(\w+)->b(\d+)\.b(\d+) = (?:1|true);',lambda m:'%s->a%s |= %du;'%(m[1],m[2],1<<int(m[3])),t)
    if t2!=t: add('clrset',t2)
    # one shared unsigned copy of a loop index; 16-bit fields read through a struct
    for m in list(re.finditer(r'for \((?:\w+ )?(\w+) = [^;()]*(?:\(\d+\))?; \1 [<!]=? [^;]*; \1\+\+\) \{ ',s))[:8]:
        d=1; z=m.end()
        while d and z<len(s): d+=(s[z]=='{')-(s[z]=='}'); z+=1
        b=s[m.end():z-1]; x=m[1]
        if 'kk' in b: continue
        c=re.sub(r'\b%s\b'%x,'kk',b.replace('IX(%s)'%x,'kk'))
        for ty in ('u32','int'): add('kk%s%d'%(ty,m.start()),s[:m.end()]+ty+' kk = '+x+'; '+c+s[z-1:])
        c=b.replace('IX(%s)'%x,'kk'); c=re.sub(r'\b%s(?= ==)|(?<=== )%s\b'%(x,x),'kk',c)
        add('kq%d'%m.start(),s[:m.end()]+'u32 kk = '+x+'; '+c+s[z-1:])
    if 's16(FIELD(u16, t' in s and 'struct FF2' not in s:
        t=re.sub(r's16\(FIELD\(u16, (t\d+), 2\)\)',r'((FF2*)\1)->f2',s)
        if t!=s:
            h=re.search(r'(?m)^[\w\* ]+fn_@A\(',t); add('ff2',t[:h.start()]+'struct FF2 { u16 z; short f2; };\n'+t[h.start():])
    # single-use locals written where they are used, one at a time
    for m in list(re.finditer(r'\b([vt]\d+) = ([^;{}]+); ',s))[:14]:
        if len(re.findall(r'\b%s\b'%m[1],s))==3: add('in '+m[1],(s[:m.start()]+s[m.end():]).replace(m[1]+';','ZZ;',1).replace(m[1],'('+m[2]+')').replace('ZZ;',m[1]+';',1))
    return V
def run(a,out):
    s=open(a).read(); ad=re.search(r'// for: (\w+)',s)[1]
    try:
        s=resolve(s); x,_=score(s); x0=x; path=[]; beam=0
        o='%s/%s.cpp'%(out,ad)
        if os.path.exists(o) and os.path.abspath(o)!=os.path.abspath(a):
            y=open(o).read(); z=score(y)[0]
            if z<x: s,x=y,z
        for r in range(int(os.environ.get('ROUNDS','6'))):
            if x==0 or x>9: break
            BASE=x; V=forms(s); SC=[(score(y)[0],n,y) for n,y in V]; b=min(SC,key=lambda z:z[0])
            # several winners at once
            if b[0]>=x:
                if x>float(os.environ.get('BEAM','0.12')) or beam>2: break
                beam+=1
                C=sorted([z for z in SC if z[0]<=x+0.02],key=lambda z:(z[0],z[1][0]=='-'))[:int(os.environ.get('W','6'))]
                bb=(x,)
                for c0,c1,c2 in C:
                    for n,y in forms(c2):
                        if y==s: continue
                        q=score(y)[0]
                        if q<bb[0]: bb=(q,c1+'&'+n,y)
                    if bb[0]<x: break
                if bb[0]>=x: break
                b=bb
            x,s=b[0],b[2]; path.append(b[1])
            # the other improving forms, one after another, without a full round
            old=x if False else None
            for q in sorted([z for z in SC if z[0]<BASE and z[1]!=b[1]],key=lambda z:z[0])[:15]:
                if x==0: break
                F=dict(forms(s))
                if q[1] not in F: continue
                z=score(F[q[1]])[0]
                if z<x: x,s=z,F[q[1]]; path.append(q[1])
    except Exception as e: print(ad,'EXC',repr(e)[:100],flush=True); return
    p='%s/%s.cpp'%(out,ad)
    if x==0: p='build/try/ti/done/%s.cpp'%ad
    open(p,'w').write(s)
    if x==0:
        for q in ('build/try/ti/%s.cpp'%ad,'build/menu/uh/%s.cpp'%ad):
            if os.path.exists(q): os.remove(q)
    print(ad,'%.3f -> %.3f'%(x0,x),' + '.join(path),'SOLVED' if x==0 else '',flush=True)
if __name__=='__main__':
    os.makedirs(sys.argv[1],exist_ok=True)
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(lambda f:run(f,sys.argv[1]),sys.argv[2:]))
    os.rmdir(D)
