# every kept near-miss: change the type of one struct member (alias sets) or swap two neighbouring assignments; keep what scores better
import os,re,glob,sys,time
from swd import *
import bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; MAXS=int(sys.argv[1]); lo,hi=sys.argv[2],sys.argv[3]; SECS=float(sys.argv[4]); NT=int(os.environ.get('NT','3'))
done=set(open(S+'/m_new.txt').read().split())
FL=[['-O2'],['-O3','-fno-strict-aliasing','-fno-exceptions'],['-O3'],['-O2','-fno-strict-aliasing'],['-O2','-fno-exceptions']]
TY=['u32','int','void*','char*','int*','float*','u16*']
pool=ThreadPool(NT); N=[0]
def sc(a,sy,s,fl,n):
    try: r=compf(sy,n,s,fl+['-fpermissive'])
    except Exception: return 9998
    return bat.sc(bat.target(a),r[1]) if r!='x' and r else 9999
def cands(s):
    out=[]
    for m in re.finditer(r'(?<=[;{] )((?:u32|int|void\*|char\*|int\*|float\*|u16\*|const char\*|[A-Z]\w*\*)) (\w+)(?=;)',s):
        # inside a struct body: the nearest unclosed brace belongs to struct
        d=0;i=m.start()
        while i>0:
            i-=1
            if s[i]=='}': d+=1
            elif s[i]=='{':
                if d==0: break
                d-=1
        h=s[max(0,i-60):i].split(';')[-1].split('}')[-1]
        if not re.search(r'\b(struct|union)\b',h) or ')' in h: continue
        for t in TY:
            if t!=m[1]: out.append(s[:m.start()]+t+' '+m[2]+s[m.end():])
    st=r'((?:[\w>.\-*\[\]()]+) (?:=|\+=|-=) [^;{}()]*(?:\([^;{}()]*\))?[^;{}()]*;)'
    for m in re.finditer(r'(?<=[;{}\n] )'+st+r'(\s+)(?='+st+')',s):
        m2=re.compile(st).match(s,m.end())
        if m2: out.append(s[:m.start()]+m2[1]+m[2]+m[1]+s[m2.end():])
    for m in re.finditer(r'(?<=\n)([ \t]*)'+st+r'\n([ \t]*)'+st+r'(?=\n)',s):
        out.append(s[:m.start()]+m[3]+m[4]+'\n'+m[1]+m[2]+s[m.end():])
    # declarations with initialisers: swap neighbours; int/u32 of locals and parameters
    dc=r'((?:const )?\b[A-Za-z_]\w*(?:<[^;<>]*>)?[*&]?(?: const)? \w+ = [^;{}]*;)'
    for m in re.finditer(r'(?<=[;{}\n] )'+dc+r'(\s+)(?='+dc+')',s):
        m2=re.compile(dc).match(s,m.end())
        if m2 and 'return' not in m[1][:7]: out.append(s[:m.start()]+m2[1]+m[2]+m[1]+s[m2.end():])
    for m in re.finditer(r'(?:(?<=[;{}(,] )|(?<=[\n(]))(const )?(u32|int|u16|bool|u8)( \w+(?: =|[,)]))',s):
        for t in ('u32','int','u16','bool','u8'):
            if t!=m[2]: out.append(s[:m.start(2)]+t+s[m.end(2):])
        if not m[1]: out.append(s[:m.start()]+'const '+s[m.start():])
    for m in re.finditer(r'\b([\w>.\-]+(?:\[\w+\])?) (\+|==|!=|<|>|<=|>=|&&|\|\||\*|&|\|) ([\w>.\-]+(?:\[\w+\])?)(?![\w(\[.\-<])',s):
        if s[m.start()-1] in '*&.>-' : continue
        op={'<':'>','>':'<','<=':'>=','>=':'<='}.get(m[2],m[2])
        out.append(s[:m.start()]+m[3]+' '+op+' '+m[1]+s[m.end():])
    # parameter by value <-> const reference in inline helpers
    for m in re.finditer(r'(?<=[(,])( ?)(const )?(\w+\*?)(&?)( \w+)(?=[,)])',s):
        ln=s.rfind('\n',0,m.start()); 
        if 'extern "C"' in s[ln+1:m.start()] and s[ln+1:m.start()].count('{')<2: continue
        if m[4]: out.append(s[:m.start()]+m[1]+m[3]+m[5]+s[m.end():])
        else: out.append(s[:m.start()]+m[1]+'const '+m[3]+'&'+m[5]+s[m.end():]); out.append(s[:m.start()]+m[1]+m[3]+'&'+m[5]+s[m.end():])
    for m in re.finditer(r'(\+\+|--)(\w+)(?=[;,)])',s): out.append(s[:m.start()]+m[2]+m[1]+s[m.end():])
    for m in re.finditer(r'(\w+)(\+\+|--)(?=[;,)])',s): out.append(s[:m.start()]+m[2]+m[1]+s[m.end():])
    for m in re.finditer(r'(\w[\w>.\-]*) (\+|-|\|)= ([^;(){}]+)(?=[;)])',s): out.append(s[:m.start()]+'%s = %s %s %s'%(m[1],m[1],m[2],m[3])+s[m.end():])
    for m in re.finditer(r'(\w[\w>.\-]*) = \1 (\+|-|\|) ([^;(){}]+)(?=[;)])',s): out.append(s[:m.start()]+'%s %s= %s'%(m[1],m[2],m[3])+s[m.end():])
    return out
import subprocess
B_='tools/ppu-gcc/'
def allf(s,fl,k):
    b=S+'/tdir/a%d_%d'%(os.getpid(),k); open(b+'.cpp','w').write(s)
    r=subprocess.run([B_+'bin/ppu-lv2-g++','-B'+B_+'libexec/gcc/ppu-lv2/4.1.1/','-B'+B_+'bin/ppu-lv2-','-Iinclude','-I'+S+'/inc']+fl+['-c','-o',b+'.o',b+'.cpp'],capture_output=True,text=True)
    if r.returncode: return []
    d=bat.dump(b+'.o'); os.remove(b+'.o'); os.remove(b+'.cpp'); o=[]
    for m in re.finditer(r'<\.(\w+)>:\n(.*?)(?=\n\n|\Z)',d,re.S):
        try: x=bat.norm(bat.parse(m[2]))
        except Exception: continue
        while x and x[-1]=='nop': x.pop()
        o.append((m[1],x))
    return o
best={}
J=[]
B={}
for l in open(S+'/best.txt'):
    p=l.split()
    if len(p)<3: continue
    B[p[0]]=(int(p[1]),p[2],p[3:])
for a,(n,fn,fl) in B.items():
    if a in done or not lo<=a<hi or n>MAXS: continue
    f=S+'/best/%s.cpp'%a
    g=sorted(glob.glob(S+'/ty/%s_*.cpp'%a)); f=g[0] if g else f
    if os.path.exists(f): J.append((f,a,fl))
for f in glob.glob(S+'/keep/hj_*.cpp')+glob.glob(S+'/ty/*.cpp'):
    a=re.findall(r'00[0-9a-f]{6}',os.path.basename(f))[-1]
    if a in done or not lo<=a<hi or (a in B and '/ty/' not in f): continue
    J.append((f,a,None))
FL0=FL
def first(t):
    n,(f,a,fl)=t; s=open(f).read(); s=s.replace('@','fn_'+a); T=bat.target(a); b=None
    for x in ([fl] if fl else FL0):
        for sy,o in allf(s,x,n):
            if abs(len(o)-len(T))>max(6,len(T)//6): continue
            v=bat.sc(T,o)
            if b is None or v<b[0]: b=(v,x,f,a,s,sy)
    return b
for r in pool.map(first,list(enumerate(J))):
    if r and r[0]<=MAXS and (r[3] not in best or r[0]<best[r[3]][0]): best[r[3]]=r
L=sorted(best.values()); print(len(J),len(L),flush=True); t0=time.time()
import random
PER=float(os.environ.get('PER','40')); random.seed(int(os.environ.get('SEED','1')))
PD=re.compile(r'((?:const )?[A-Za-z_]\w*(?:<[^<>;]*>)?(?: const)?)\s*\*\s*(?:const )?(\w+)(?=\s*(?:,|\)|=))')
def close(s,i):
    d=0
    for j in range(i,len(s)):
        if s[j]=='{': d+=1
        elif s[j]=='}':
            d-=1
            if d==0: return j
    return len(s)
def reps(body,name,ty):
    R=[m for m in re.finditer(r'(?<![\w.>])%s(?!\w)'%re.escape(name),body)]
    new='((%s*)HNAME)'%ty; n=len(R)
    if not n: return []
    def do(ix):
        o='';l=0
        for k,m in enumerate(R):
            o+=body[l:m.start()]+(new if k in ix else m[0]); l=m.end()
        return o+body[l:]
    S_=[set(range(n))]
    if n>1:
        S_+=[{k} for k in range(n)][:12]
        if n>2: S_+=[set(range(n))-{k} for k in range(n)][:12]+[set(range(k,n)) for k in range(1,n-1)][:8]
    return [do(x) for x in S_]
def hc(s):
    out=[]
    for m in PD.finditer(s):
        ty,nm=m[1],m[2]
        if ty in('return','else','new','delete'): continue
        rest=s[m.end():]
        t=re.match(r'[^;{}]*\)\s*(?:const\s*)?(?::[^{;]*)?\{',rest)
        if t and not rest.lstrip().startswith('='):
            b0=m.end()+t.end(); b1=close(s,b0-1); body=s[b0:b1]
            for T_ in ('u32','int')[:1]:
                for x in reps(body,nm,ty): out.append(s[:b0]+' %s HNAME = (%s)%s;'%(T_,T_,nm)+x+s[b1:])
        t=re.match(r'\s*=\s*([^;{}]*);',rest)
        if t:
            b0=m.end()+t.end(); d=0; b1=len(s)
            for j in range(b0,len(s)):
                if s[j]=='{': d+=1
                elif s[j]=='}':
                    d-=1
                    if d<0: b1=j; break
            body=s[b0:b1]
            for x in reps(body,nm,ty)[:14]: out.append(s[:b0]+' u32 HNAME = (u32)%s;'%nm+x+s[b1:])
            x=reps(body,nm,ty)
            if x: out.append(s[:m.start()]+'u32 HNAME = (u32)(%s);'%t[1]+x[0]+s[b1:])
    return out

import itertools as _it
_c=_it.count(int(time.time())%9000)
def mh(s):
    o=hc(s)
    if not o: return s
    x=random.choice(o); k='h%d_'%next(_c); return x.replace('HNAME',k)
import itertools
HD=re.compile(r'(\w+)\(([^(){};]*)\)(\s*(?:const\s*)?(?:throw\(\)\s*)?(?::[^{;]*)?)\{')
def pc(s):
    out=[]
    for m in HD.finditer(s):
        if m[1] in ('if','for','while','switch','catch','sizeof') or not m[2].strip() or m[2].strip()=='void': continue
        P=[p.strip() for p in m[2].split(',')]; Q=[]
        for k,p in enumerate(P):
            q=re.match(r'^(.*[\s*&])(\w+)$',p)
            if q and q[2] not in ('int','char','u32','u8','u16','s32','const','long','short','float') and '=' not in p: Q.append((k,q[1].strip(),q[2]))
        if not Q: continue
        sets=[c for r in (1,2) for c in itertools.combinations(Q,r)]
        if len(Q)>2: sets.append(tuple(Q))
        for c in sets[:24]:
            R=list(P); d=''
            for k,t,n in c: R[k]='%s %s0_'%(t,n); d+=' %s %s = %s0_;'%(t,n,n)
            ini=m[3]
            for k,t,n in c: ini=re.sub(r'\b%s\b(?!\()'%n,n+'0_',ini)
            out.append(s[:m.start(2)]+', '.join(R)+')'+ini+'{'+d+s[m.end():])
    return out
def mut(cs):
    if random.random()<0.3:
        o=pc(cs)
        if o: cs=random.choice(o)
    if random.random()<0.3: cs=mh(cs)
    if random.random()<0.3: return cs
    for _ in range(random.choice((1,1,2,2,3))):
        c=cands(cs)
        if not c: return cs
        cs=random.choice(c)
    return cs
for b,fl,f,a,s,sy in L:
    if time.time()-t0>SECS: print('time',a); break
    cur=b;cs=s;t1=time.time();seen={s}
    while cur and time.time()-t1<PER:
        c=[]
        for _ in range(200):
            x=mut(cs)
            if x not in seen: seen.add(x); c.append(x)
            if len(c)>=NT*12: break
        if not c: break
        R=pool.map(lambda t:(sc(a,sy,t[1],fl,t[0]+10),random.random(),t[0]),list(enumerate(c)))
        m=min(R)
        if m[0]<=cur:
            if m[0]<cur: open(S+'/ty/%s_%03d.cpp'%(a,m[0]),'w').write(('// flags: '+' '.join(fl)+'\n' if not c[m[2]].startswith('// flags') else '')+c[m[2]]); t1=max(t1,time.time()-PER*0.6)
            cur=m[0]; cs=c[m[2]]
    if cur<b: print(a,b,'->',cur,fl,os.path.basename(f),sy,flush=True)
print('end',time.time()-t0)
