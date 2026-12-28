exec(open(__import__('os').environ['S']+'/m44.py').read().split("fs=[]")[0])
import re
def slots(I): return [int(m[1]) for x in I for m in [re.match(r'addi r3,r1,(\d+)',x)] if m]
print(slots(bat.target('00bddfa8')),slots(bat.target('00bde220')))
nm=['a','b','c','d','e','g']; nn=['cnt * 16']*4+['cnt * 4','cnt']
CALL={'dir':'fn_0002b8ec(K(tag), %s, %s);','Fr':'Fr(tag, %s, %s);','Fc':'Fc(K(tag), %s, %s);','Fv':'Fv(K(tag), %s, %s);','loc':'{ K k(tag); fn_0002b8ec(k, %s, %s); }','locc':'{ K k(tag); Fc(k, %s, %s); }','m':'mf(%s, %s);','Ft':'Ft(tag, %s, %s);'}
fs=[];nms=[]
for a0,rest,last,shape in itertools.product(CALL,CALL,CALL,('flat','ar','ar2')):
    f=lambda w,p,n:'if (%s) %s'%(p,CALL[w]%(p,n))
    b1=f(a0,'a','cnt * 16'); b2=' '.join(f(rest,p,n) for p,n in list(zip(nm,nn))[1:]); z='a = 0; b = 0; c = 0; d = 0; e = 0; g = 0;'
    t='if (r) { %s r = 0; } w = 0; tag = -1; ff = 0; cnt = 0;'%(CALL[last]%('r','(cnt * 112) & ~15'))
    if shape=='flat': st='struct P { u32 v; u32 ff; u32 cnt; int tag; Rec* r; u32 w; void *a, *b, *c, *d, *e, *g; void mf(void* p, u32 n) { fn_0002b8ec(K(tag), p, n); } void go() { %s %s %s %s } };\n'%(b1,b2,z,t)
    else: st='struct Pb { u32 v; u32 ff; u32 cnt; int tag; Rec* r; u32 w; void mf(void* p, u32 n) { fn_0002b8ec(K(tag), p, n); } void go0() { %s } };\nstruct P : Pb { void *a, *b, *c, *d, *e, *g; void ar() { %s %s %s } void go() { ar(); %s } };\n'%(t,b1,b2,z,'go0();' if shape=='ar' else 'Pb::go0();')
    if shape=='ar2': st=st.replace('void go() { ar();','void go() { %s %s %s'%(b1,b2,z))
    fs.append(KK[0]+'\n'+KB+'static inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }\nstatic inline void Ft(const int& t, void* p, u32 n) { K k(t); fn_0002b8ec(k, p, n); }\n'+st+'extern "C" void @(P* p) { p->go(); }\n'); nms.append((a0,rest,last,shape))
T=bat.target('00bddfa8')
def g(t):
    n,s=t; r=compf('fn_00bddfa8',n,W+s.replace('@','fn_00bddfa8'),['-O2'])
    return (bat.sc(T,r[1]),n,len(r[1]),slots(r[1])) if r!='x' else (9999,n,0,[])
R=sorted(ThreadPool(2).map(g,list(enumerate(fs))))
for r in R[:4]: print(r,nms[r[1]])
want=slots(T)
for r in R:
    if r[3]==want: print('SL',r,nms[r[1]])
if ERR: print(ERR[0])
open(S+'/h_00bddfa8.cpp','w').write(W+fs[25].replace('@','fn_00bddfa8'))
