import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
random.seed(int(os.environ.get('SEED','1')))
s=open(S+'/ty/00c36454_012.cpp').read()
j=s.index('struct E { u16'); s=s[:j]+'''struct E { u32 a, b, c; struct Sub { char c[16]; ~Sub() __asm__("fn_00c2f8d8"); } s; E(const E& o) __asm__("fn_00c2ee04"); ~E() { } };
struct Y { E* a; E* b; E* c; };
struct X { Y y; Vec<E> v; };
extern "C" void fn_00c36200(X* p, const X& o) { new (p) X(o); }
'''
import time
M='GV_AI static T* z(It a, It b, T* d) { for (; a.p != b.p; ++d) { construct(d, *a.p); a.p = gp(a) + 1; } return d; }'; assert M in s
for a_,b_ in (('static void construct(T* p, const T& v) { construct1(p, v); }','static void construct(T* p, const T& v) __asm__("fn_00c2ee04");'),('    void tidy() { if','    void tidy() __asm__("fn_00c35800"); void tidy_() { if'),('fn_00c3165c','fn_00c326ec')):
    assert a_ in s; s=s.replace(a_,b_)

UN='union { u32 u; T* p; };'
O=dict(par=['It a, It b','It a, const It& b','const It& a_, It b','It a, T* b_','const It& a_, const It& b','It a_, It b','T* a_, T* b_'],
 cond=['a.p != b.p','b.p != a.p','!(a.p == b.p)','nv(a, b)','nr(a, b)','!ev(a, b)','!er(a, b)','a.u != b.u'],
 step=['++a.p','a.p++','a = It(a.p + 1)','a.p = gp(a) + 1','ir(a)','ia(a, 1)','a = ip(a, 1)','io(a)','a.p = nx(a.p)','a.p = nx2(a)','a.u += sizeof(T)','{ It t = a; ++t.p; a = t; }'],
 de=['*a.p','dv(a)','dr(a)','*gp(a)','*gr(a)','a.p[0]'],
 ds=['++d','d++','d += 1','d = d + 1'],
 sh=[0,1,2,3,4],
 un=[UN,'T* p;','union { T* p; u32 u; };','union { u32 u; T* p; T* q; };'],
 con=['construct'],
 y=['struct Y { u32 a; u8 b; u32 c; };','struct Y { E* a; u8 b; E* c; };'],
 nx=['T* nx = d;','T* const nx0 = d; T* nx = nx0;'], cl=['for (; nx != d; ) destroy1(nx++);','while (nx != d) { T* q = nx; ++nx; destroy1(q); }','for (; nx != d; ) { T* q = nx++; destroy1(q); }','for (; d != nx; ) destroy1(nx++);','for (T* q = nx; q != d; ) { T* r = q; q = r + 1; destroy1(r); }','for (; nx != d; ++nx) destroy1(nx);','destroy(nx, d);','destroyr(nx, d);','while (nx != d) { destroy1(nx); ++nx; }'], w=[0,1,2,3])
def wrap(o,par,pre,b):
    n,c,w=o['nx'],o['cl'],o['w']
    if w==0: return 'GV_AI static T* z(%s, T* d) { %s%s try { %s } catch (...) { %s throw; } return d; }'%(par,pre,n,b,c)
    if w==1: return 'GV_AI static T* z(%s, T* d) { %s%s try { %s } catch (...) { %s throw; } return d; }'%(par,n,pre,b,c)
    if w==2: return 'GV_AI static T* z1(It a, It b, T* d) { %s try { %s } catch (...) { %s throw; } return d; } GV_AI static T* z(%s, T* d) { %sreturn z1(a, b, d); }'%(n,b,c,par,pre)
    return 'GV_AI static T* z1(%s, T* d) { %s%s try { %s } catch (...) { %s throw; } return d; } GV_AI static T* z(T* a, T* b, T* d) { return z1(a, b, d); }'%(par,pre,n,b,c)
def mk(o):
    par=o['par']; pre=''
    if 'a_' in par: pre+='It a = It(a_); ' if 'T*' in par else 'It a = a_; '
    if 'b_' in par: pre+='It b = It(b_); '
    c='%s(d, %s);'%(o['con'],o['de']) if o['con']!='CP' else 'new (d) T(%s);'%o['de']
    st=o['step']; br=st[0]=='{'
    st1=st if br else st+';'
    sh=o['sh']
    if br and sh in(0,1): sh=2
    b={0:'for (; %s; %s, %s) %s'%(o['cond'],st,o['ds'],c),1:'for (; %s; %s, %s) { %s }'%(o['cond'],o['ds'],st,c),
       2:'for (; %s; %s) { %s %s }'%(o['cond'],o['ds'],c,st1),3:'while (%s) { %s %s; %s }'%(o['cond'],c,o['ds'],st1),4:'while (%s) { %s %s %s; }'%(o['cond'],c,st1,o['ds'])}[sh]
    x=s.replace(M,wrap(o,par,pre,b)).replace(UN,o['un']).replace('struct Y { E* a; E* b; E* c; };',o['y'])
    if 'u;' not in o['un']: x=x.replace('a.u != b.u','a.p != b.p').replace('a.u += sizeof(T)','a.p += 1')
    return x
T=bat.target('00c36200'); t0=time.time(); seen={}; k=[0]
def ev(o):
    key=tuple(o.values())
    if key in seen: return seen[key]
    k[0]+=1
    try: q=swd.compf('fn_00c36200',300+k[0]%200,mk(o),['-O2']); v=bat.sc(T,q[1]) if q!='x' else 999
    except Exception: v=999
    seen[key]=v; return v
best=(999,None); G={'par':'It a, const It& b','cond':'a.u != b.u','step':'ir(a)','de':'a.p[0]','ds':'d++','sh':1,'un':'T* p;','con':'construct','y':'struct Y { u32 a; u8 b; u32 c; };','nx':'T* nx = d;','cl':'for (; nx != d; ) destroy1(nx++);','w':2}
while time.time()-t0<float(os.environ.get('TL','105')) and best[0]>0:
    c=dict((n,random.choice(v)) for n,v in O.items()); 
    c=dict(G)
    p=pool.map(ev,[c]+[dict((n,random.choice(v)) for n,v in O.items()) for _ in range(2)]); cs=p[0]; bad=0
    while bad<8 and time.time()-t0<float(os.environ.get('TL','105')):
        L=[]
        for _ in range(3):
            d=dict(c)
            for n in random.sample(list(O),random.choice((1,1,2,3))): d[n]=random.choice(O[n])
            L.append(d)
        r=pool.map(ev,L); m=min(range(3),key=lambda i:r[i])
        if r[m]<=cs: bad=0 if r[m]<cs else bad+1; cs=r[m]; c=L[m]
        else: bad+=1
        if cs<best[0]: best=(cs,c); print(cs,c,flush=True); open(S+'/n101_best_%s.cpp'%os.environ.get('SEED','1'),'w').write(mk(c))
print(len(seen),best[0])
