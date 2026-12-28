# opo.py ADDR FILE SYM FOCUS-REGEX FLAGS...: operand-order climb on the lines that match FOCUS (param copies, local copies, swapped operands, casts)
import os,sys; A=sys.argv; S=os.environ['S']; sys.path.insert(0,S)
from go import *
import time
src=open(S+'/pcp.py').read(); i=src.index('import itertools\nHD='); j=src.index('\nfor b,fl,f,a,s,sy in L:',i); exec(src[i:j],globals())
a,f,sy,foc=A[1:5]; fl=A[5:] or ['-O2']; T=bat.target(a); full=open(f).read(); foc=re.compile(foc)
random.seed(int(os.environ.get('SEED','1'))); TL=float(os.environ.get('TL','100')); pl=ThreadPool(int(os.environ.get('NT','3')))
LN=full.split('\n'); IX=[k for k,l in enumerate(LN) if foc.search(l)]; print('lines',IX)
W=r'(?:\((?:u32|int|u16|u16\*|s32)\))?\(?[A-Za-z_][\w>.\-]*(?:\(\))?(?:\[\w+\])?(?: \* 2| \* sizeof\(u16\))?\)?'
CMP=re.compile(r'(?<=[ (!])(%s) (<|>|<=|>=|==|!=|\+) (%s)(?=[;) ,])'%(W,W))
cnt=[0]
def op(l):
    k=random.random(); 
    if k<0.3:
        M=list(CMP.finditer(l))
        if not M: return l
        m=random.choice(M); o={'<':'>','>':'<','<=':'>=','>=':'<='}.get(m[2],m[2])
        if m[1].count('(')!=m[1].count(')') or m[3].count('(')!=m[3].count(')'): return l
        return l[:m.start()]+m[3]+' '+o+' '+m[1]+l[m.end():]
    if k<0.5:
        o=pc(l); return random.choice(o) if o else l
    if k<0.8:
        D=list(re.finditer(r'\b(u32|int|u16|const u32) (\w+) = ([^;]+);',l))
        if not D: return l
        m=random.choice(D); v=m[2]; cnt[0]+=1; c='c%d_'%cnt[0]
        rest=l[m.end():]; R=list(re.finditer(r'(?<![\w.>])%s(?!\w| = |\+\+|--)'%v,rest))
        if not R: return l
        r=random.choice(R); 
        if 'for (' in l[max(0,m.start()-6):m.start()]: return l
        t=random.choice(('int','u32')); return l[:m.end()]+' %s %s = %s;'%(t,c,v)+rest[:r.start()]+random.choice(('(u32)','(u32)','','(int)'))+c+rest[r.end():]
    if k<0.9:
        P=[('n()','used.count'),('used.count','n()'),('(u32)',''),('(int)',''),('u32 m','int m'),('int m','u32 m'),('const u32& ','u32 '),('const u16& ','u16 ')]
        x,y=random.choice(P); R=[m.start() for m in re.finditer(re.escape(x),l)]
        if not R: return l
        r=random.choice(R); return l[:r]+y+l[r+len(x):]
    M=list(re.finditer(r'(?<=[ (])(\w+)(?= (?:<|>|<=|>=|\+) )',l))
    if not M: return l
    m=random.choice(M); return l[:m.start()]+random.choice(('(u32)','(int)'))+l[m.start():]
def mk(L): 
    x=list(L)
    for _ in range(random.choice((1,1,2,3))):
        k=random.choice(IX); x[k]=op(x[k])
    return x
def ev(t):
    try: q=swd.compf(sy,700+t[0]%200,'\n'.join(t[1]),fl); return bat.sc(T,q[1]) if q!='x' else 9999
    except Exception: return 9998
cur=ev((0,LN)); best=cur; print('start',cur); cs=LN; seen=set(); t0=time.time(); st=0; bs=LN
while best and time.time()-t0<TL:
    C=[]
    for _ in range(80):
        x=mk(cs); z='\n'.join(x[k] for k in IX)
        if z not in seen and len(z)<20000: seen.add(z); C.append(x)
        if len(C)>=18: break
    if not C: cs=bs; continue
    R=pl.map(ev,list(enumerate(C))); m=min(range(len(C)),key=lambda q:(R[q],random.random()))
    if R[m]<=cur:
        st=0 if R[m]<cur else st+1; cur=R[m]; cs=C[m]
    else: st+=1
    if cur<best: best=cur; bs=cs; print(int(time.time()-t0),best,flush=True); open(S+'/opo_%s.cpp'%a,'w').write('\n'.join(cs))
    if st>40: cs=bs; cur=best; st=0
print('end',best,len(seen))
