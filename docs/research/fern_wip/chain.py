# destructor chains: spec = levels from the base up, each a list of members 'Kind@off'
import p6s; from p6s import *
import re,itertools,contextlib,io,struct
_d=open('orig/EBOOT.elf','rb').read()
_ph=struct.unpack('>Q',_d[32:40])[0]
_sg=[struct.unpack('>IIQQQQQQ',_d[_ph+i*56:_ph+i*56+56]) for i in range(struct.unpack('>H',_d[56:58])[0])]
def words(a,n):
    for t,f,o,v,p,fs,ms,al in _sg:
        if t==1 and v<=a<v+fs: return struct.unpack('>%dI'%n,_d[o+a-v:o+a-v+4*n])
FS={}
for l in open('config/functions.txt'):
    m=re.match(r'(?:0x)?([0-9a-f]{8})\s+(\S+)',l)
    if m: FS[int(m.group(1),16)]=int(m.group(2),16)
def d0size(a):
    a=int(a,16); w=words(a,FS[a]//4)
    for i,x in enumerate(w):
        if x>>26==18 and x&3==1:
            t=x&0x3fffffc; t-=0x4000000 if t&0x2000000 else 0
            if a+4*i+t==0xb2dfdc:
                for j in range(i-1,i-5,-1):
                    if w[j]>>16==0x3880: return w[j]&0xffff
E={'Ar':'if (d) { for (u32 i = 0; i < n; i++) { T*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; }',
 'Bf':'char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0;',
 'Be':'char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); n = 0; p = 0;',
 'Op':'if (p) { fn_00b2decc(p); p = 0; }','Og':'if (p) { fn_00b2f4a0(p); p = 0; }','Of':'if (p) { fn_00b2f4a0(p); p = 0; }',
 'Pn':'if (p) fn_00b2e380(p, n * K); p = 0; n = 0;','Pm':'if (p) fn_00b2e380(p, n * K); n = 0; p = 0;','Pa':'if (p) fn_00b2e380(p, n * K); n = p = 0;','Pb':'if (p) fn_00b2e380(p, n * K); p = 0; u32 z = 0; n = z;','Pc':'u32* q = &n; if (p) fn_00b2e380(p, n * K); *q = 0; p = 0;','Oq':'if (p) { fn_00b2decc(p); p = 0; }','Vd':'if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; }',
 'Av':'if (d) { fn_00b2e380(d, cap * K); d = 0; cap = 0; n = 0; }','Pr':'if (p) fn_00b2e380(p, n);'}
F={'Ar':'u32 cap; u32 n; T** d;','Bf':'u32 n; char* p;','Be':'u32 n; char* p;','Op':'void* p;','Og':'void* p;','Of':'void* p; int n;','Pn':'Kt<K>* p; u32 n;','Pm':'Kt<K>* p; u32 n;','Av':'u32 cap; u32 n; void* d;','Pr':'void* p; u32 n;','Pa':'u32 p; u32 n;','Pb':'void* p; u32 n;','Pc':'void* p; u32 n;','Oq':'void* p;','Vd':'u32 cap; u32 n; T* d;'}
SZ={k:4*v.count(';') for k,v in F.items()}
PRE='extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }\n'
def dec(kinds):
    s=PRE+('template <int K> struct Kt { char c[K]; };\n' if any(k[0]=='P' and k!='Pr' for k in kinds) else '')
    for k in F:
        for c in ('','c'):
            if k+c in kinds:
                tp={'Ar':'template <class T> ','Vd':'template <class T> ','Pn':'template <int K> ','Pa':'template <int K> ','Pb':'template <int K> ','Pc':'template <int K> ','Pm':'template <int K> ','Av':'template <int K> '}.get(k,'')
                s+='%sstruct %s { %s void clr() { %s }%s };\n'%(tp,k+c,F[k],E[k],'' if c else ' ~%s() { clr(); }'%k)
    if 'Oq' in s: s=s.replace('struct Oq {','struct Oq0 {').replace('~Oq()','~Oq0()')+'struct Oq { Oq0 a; };\n'
    return s+'struct stub_C { virtual ~stub_C(); int z; };\n'
def gen(a,levels,d0,body='',pre=''):
    s=''; off=8; prev='stub_C'; n=len(levels); ks=set()
    for i,l in enumerate(levels):
        nm='T' if i==n-1 else 'L%d'%i; o=[]; bd=''
        for k,m in enumerate(l):
            t,p=m.split('@'); p=int(p)
            if p>off: o.append('int z%d[%d];'%(k,(p-off)//4))
            if t in 'fgh': o.append('void* %s;'%t); off=p+4; continue
            b,num,c=re.match(r'([A-Za-z]{2})(\d*)(c?)$',t).groups(); ks.add(b+c); num='E' if b=='Vd' else num
            if b=='Vd': ks.add('Op'); ks.add('Bf')
            o.append('%s%s m%d;'%(b+c,'<void>' if b=='Ar' else '<%s>'%num if num else '',k))
            if c: bd=' m%d.clr();'%k+bd
            off=p+SZ[b]
        if i==n-1:
            s+='struct T : %s { %s virtual ~T(); %s};\nT::~T() {%s%s}\n// as ._ZN1TD%dEv %s\n'%(prev,' '.join(o),'void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, %d); } '%d0 if d0 else '',body,bd,0 if d0 else 1,a)
        else: s+='struct %s : %s { %s virtual ~%s() {%s} };\n'%(nm,prev,' '.join(o),nm,bd)
        prev=nm
    return W+dec(ks)+pre+s if 'Vd' not in ks else W+dec(ks).replace('template <class T> struct Vd',pre+'template <class T> struct Vd')+s
PK=['Pn','Pm']
def alts(m):
    t,p=m.split('@')
    if t[:2] in('Bf',): r=['Bf','Be']
    elif t[:2]=='Pn': r=[k+t[2:] for k in PK]
    elif t in 'fgh': r=[t]
    else: r=[t]
    return [x+'@'+p for x in r]
def sweep(a,levels,body='',pre='',maxx=2,alt=1):
    n=len(levels); out=[]; d0=d0size(a)
    fl=[m for l in levels for m in l]
    for ch in itertools.product(*[alts(m) if alt else [m] for m in fl]):
        it=iter(ch); LV=[[next(it) for _ in l] for l in levels]
        for x in range(maxx+1):
            for pos in itertools.combinations_with_replacement(range(n+1),x):
                L=[]
                for i in range(n+1):
                    L+=[[]]*pos.count(i)
                    if i<n: L.append(LV[i])
                if body and pos.count(n): continue
                out.append((str(L).replace("'",''),gen(a,L,d0,body,pre)))
    return out
import os
def run(specs,show=14):
    flags(['-O3'])
    for a,sp in specs.items():
        if os.path.exists(os.environ['S']+'/hkok/%s.cpp'%a): continue
        b=io.StringIO()
        try:
            with contextlib.redirect_stdout(b): go(a,sp,1,show)
        except Exception as e: print(a,'EXC',str(e)[:200]); continue
        t=b.getvalue()
        if 'MATCH' in t: print(a,'MATCH',t.split('\n')[0][:90])
        else: print(a,t)
