# qw2.py SECS SEED ADDR...: quicksort forms with wrapper depth on swap, middle, compare and the outer function
import sys; XR9=sys.argv[1:]; sys.argv=['x','1']
import qgo; from qgo import *
import random,time
XX={'00df4b98':('struct C5 { u32 z[5]; u32 a, b; u32 y[6]; u32 k; };\nstruct V5 { u32 z[52]; u32 k; };\ntypedef C5* D;\n','return a->k < b->k || (a->k == b->k && ((V5*)(me ^ (a->a ^ a->b)))->k < ((V5*)(me ^ (b->a ^ b->b)))->k); } u32 me; void zz() {'),
'00df4b98b':('struct C5 { u32 z[5]; u32 a, b; u32 y[6]; u32 k; };\nstruct V5 { u32 z[52]; u32 k; };\ntypedef C5* D;\n','if (a->k < b->k) return true; if (a->k > b->k) return false; V5* x = (V5*)(me ^ a->a ^ a->b); V5* y = (V5*)(me ^ b->a ^ b->b); return x->k < y->k; } u32 me; void zz() {'),
'00d7f5c8':('struct V4 { vector float q; float w() const { return ((const float*)&q)[3]; } };\nstruct D { V4 a, b; u32 k[4]; };\n','return a.b.w() < b.b.w();'),
'00d7f5c8b':('struct V4 { vector float q; float w() const { return ((const float*)&q)[3]; } };\nstruct D { V4 a, b; u32 k0, k1, k2, k3; };\n','return a.b.w() < b.b.w();'),
'00e75d60':('struct D { vector unsigned int a, b; u32 key() const { return *(const u32*)&a; } };\n','return a.key() < b.key();'),
'00e75d60b':('struct V4 { vector float q; };\nstruct D { V4 a, b; u32 key() const { return *(const u32*)this; } };\n','return a.key() < b.key();')}
V4U='struct V4 { vector float q; V4() {} V4(const V4& o) { q = o.q; } V4& operator=(const V4& o) { q = o.q; return *this; } float w() const { return ((const float*)&q)[3]; } };\n'
W5='struct C5 { u32 z[5]; u32 a, b; u32 y[6]; u32 k; };\nstruct V5 { u32 z[52]; u32 k; };\ntypedef C5* D;\n'
XX.update({'00d7f5c8c':(V4U+'struct D { V4 a, b; u32 k0, k1, k2, k3; };\n','return a.b.w() < b.b.w();'),'00d7f5c8d':(V4U+'struct D { V4 a, b; void* k0; u32 k1, k2, k3; };\n','return a.b.w() < b.b.w();'),
'00e75d60c':(V4U+'struct D { V4 a, b; u32 key() const { return *(const u32*)this; } };\n','return a.key() < b.key();'),
'00e75d60d':(V4U+'struct D { union { u32 k; u32 z[4]; vector unsigned int q; }; V4 b; };\n','return a.k < b.k;'),
'00df4b98c':(W5,'if (a->k < b->k) return true; if (a->k > b->k) return false; V5* x = (V5*)((a->a ^ a->b) ^ me); V5* y = (V5*)((b->a ^ b->b) ^ me); return x->k < y->k; } u32 me; void zz() {'),
'00df4b98d':(W5,'if (a->k < b->k) return true; if (a->k > b->k) return false; return ot(a)->k < ot(b)->k; } u32 me; V5* ot(C5* c) const { return (V5*)(me ^ (c->a ^ c->b)); } void zz() {'),
'00df4b98e':(W5,'if (a->k < b->k) return true; if (a->k > b->k) return false; u32 x = a->a ^ a->b; u32 y = b->a ^ b->b; return ((V5*)(x ^ me))->k < ((V5*)(y ^ me))->k; } u32 me; void zz() {'),
'00df4b98f':(W5,'if (a->k == b->k) return ((V5*)(me ^ (a->a ^ a->b)))->k < ((V5*)(me ^ (b->a ^ b->b)))->k; return a->k < b->k; } u32 me; void zz() {')})
for l_,d_ in (('e','struct D { V4 a, b; u32 k[3]; u32 k3; };'),('f','struct K { u32 x, y, z; };\nstruct D { V4 a, b; K k; u32 k3; };'),('g','struct D { V4 a, b; u32 k0; u32 k[3]; };'),('h','struct K { u32 x, y, z; };\nstruct D { V4 a, b; K k; u16 k3, k4; };'),('i','struct D { V4 a, b; u32 k0, k1, k2, k3; D() {} D(const D& o) { a = o.a; b = o.b; k3 = o.k3; k0 = o.k0; k1 = o.k1; k2 = o.k2; } D& operator=(const D& o) { a = o.a; b = o.b; k0 = o.k0; k1 = o.k1; k2 = o.k2; k3 = o.k3; return *this; } };'),('j','struct D { V4 a, b; u32 k[4]; };'),('k','struct K { u32 x, y, z, w; };\nstruct D { V4 a, b; K k; };')):
    XX['00d7f5c8'+l_]=(V4U+d_+'\n','return a.b.w() < b.b.w();')
qt.X.update(XX); _T=bat.target; bat.target=lambda a:_T(a[:8])
OFF=int(os.environ.get('QOFF','0'))
def chain(name,sig,args,ret,d,tp='class T'):
    r='' ; 
    for i in range(1,d+1): r+='template <%s> static inline %s %s%d(%s) { %s%s%s(%s); }\n'%(tp,ret,name,i,sig,'' if ret=='void' else 'return ',name,'' if i==1 else str(i-1),args)
    return r
WX=dict(sd=range(6),ms=('-','h','s','hs'),lt=range(4),ij=('-','v','k'),q=range(4),nd=('-','a','b','c'),s1=('-','p','x','h','g','c'),s2=('-','p','x','h','g','c','P'),s3=('-','m'),cf=(0,1,2,3))
def form2(k,x):
    f=form(k[:6]); sd,ms,lt,ij,q,nd,s1,s2,s3,cf=x; w=k[5]; tl='class T, class L'
    pre,body=f.split('template <class T, class L> inline void quickSortRecursive',1) if w in 'irp' else ('',f.split('template <class T, class L> inline void quickSortRecursive',1)[1])
    if sd:
        if w in 'xd': return None
        pre+=chain('sw','T& a, T& b' if w=='r' else 'T* a, int i, int j','a, b' if w=='r' else 'a, i, j','void',sd); body=body.replace('sw(','sw%d('%sd)
    if ms!='-':
        e={'h':'mid_(d, h)','s':'(d + h) / 2','hs':'mid_(d, h) '}[ms]
        if 'mid_' in e: pre+='static inline int mid_(int a, int b) { return (a + b) >> 1; }\n'
        body=body.replace('(d + h) >> 1',e)
    if lt:
        pre+='template <class T, class L> static inline bool lt_(L& less, const T& a, const T& b) { return less(a, b); }\n'
        for i in range(1,lt): pre+='template <class T, class L> static inline bool lt_%d(L& less, const T& a, const T& b) { return lt_%s(less, a, b); }\n'%(i,'' if i==1 else str(i-1))
        n='lt_%s('%('' if lt==1 else str(lt-1)); body=body.replace('while (less(','while (%sless, '%n)
    if ij=='v': body=body.replace('j++;','++j;').replace('i--;','--i;')
    if ij=='k': body=body.replace('(T* a, int d, int h, L less) {','(T* p, int d, int h, L less) { T* a = p;')
    if nd=='a': body=body.replace('while (','while (true && ')if 0 else body.replace('int i, j;','int i; int j;').replace('int j, i;','int j; int i;')
    if nd=='b': body=body.replace('quickSortRecursive(a, d, i, less)','quickSortRecursive<T, L>(a, d, i, less)')
    if nd=='c': body=body.replace('T* a, int d, int h, L less','T* const a, int d, int h, const L less') if 'T* p' not in body else body
    ACC={'p':'*(a + I)','x':'I[a]','h':'el_(a, I)','g':'*el_p(a, I)','c':'elc(a, I)'}
    if s3=='m': body=re.sub(r'T m( __attribute__\(\(aligned\(16\)\)\))?;',lambda z:'T m%s, e_;'%(z[1] or ''),body)
    if s1 in ACC: body=body.replace('a[j], m)',ACC[s1].replace('I','j')+', m)')
    if s2 in ACC: body=body.replace('m, a[i])','m, '+ACC[s2].replace('I','i')+')')
    if s2=='P':
        body=re.sub(r'while \((\w+\((?:less, )?)m, a\[i\]\)\) (i--|--i);',r'{ T* p_ = a + i; while (\1m, *p_)) { \2; p_--; } }',body)
    pre+='template <class T> static inline T& el_(T* a, int i) { return a[i]; }\ntemplate <class T> static inline T* el_p(T* a, int i) { return a + i; }\ntemplate <class T> static inline const T& elc(const T* a, int i) { return a[i]; }\n'
    r=pre+'template <class T, class L> inline void quickSortRecursive'+body
    return r,q
def src2(a,k,n):
    r=form2(k[:6],k[7:]); 
    if r is None: return None
    r,q=r; op=k[6]
    if a in Z: d,sig=Z[a]; qq=Q.replace('O()','cmpf').replace('void ff',sig+'\nvoid ff')
    else:
        d,e=qt.X[a]; cf=k[16] if len(k)>16 else 0
        if cf:
            fl=lambda e:re.sub(r'(?<![\w])([ab](?:\.|->)[\w.\->()]*?) (<|>|==) ([ab](?:\.|->)[\w.\->()]*\w(?:\(\))?)',lambda z:'%s %s %s'%(z[3],{'<':'>','>':'<','==':'=='}[z[2]],z[1]),e)
            if cf==1: e=fl(e)
            if cf==2: e=re.sub(r'^return (.*);$',r'if (\1) return true; return false;',e)
            if cf==3: e=re.sub(r'^return (.*);$',r'return (\1) ? true : false;',fl(e))
        if op>=10: d=qt.BM+d; op-=10
        d+='struct O { inline %s { %s } };\n'%(qt.OP[op],e); qq=Q
    if q:
        c=''.join('template <class T, class L> static inline void quickSort%d(T* a, int n, L less) { quickSort%s(a, n, less); }\n'%(i,'' if i==1 else str(i-1)) for i in range(1,q+1))
        i=qq.rindex('\n',0,qq.index('void ff')); h=qq[i:].index('void ff'); cc=qq[i:]; qq=qq[:i]+'\n'+c+cc.replace('quickSort(','quickSort%d('%q)
    return PRE+d+''.join('extern int d%d;'%z for z in range(n))+'\n'+r+qq
AXQ=(OD,IN,CO,TL,ED,SW,[x+10*y for x in range(len(qt.OP)) for y in (0,1)])+tuple(list(v) for v in WX.values())
if __name__=='__main__':
    rnd=random.Random(int(XR9[1])); t0=time.time(); AA=XR9[2:]; T={a:bat.target(a) for a in AA}; P={a:[] for a in AA}; seen=set()
    def g(j):
        q,(a,k,n)=j; s=src2(a,k,n)
        if s is None: return 9999,a,k,n
        r=comp(q+OFF,s); return (9999 if isinstance(r,str) else bat.sc(T[a],r[1])),a,k,n
    for a in AA:
        f=S+'/q2_%s.txt'%a
        if os.path.exists(f) and not os.path.exists(S+'/q4_%s.txt'%a): P[a]=[(9999,z[1],z[2]+('-','-','-',0),z[3]) for z in map(eval,open(f))]
        f=S+'/q4_%s.txt'%a
        if os.path.exists(f): P[a]=[eval(l) for l in open(f)]
    with ThreadPoolExecutor(4) as ex:
        while time.time()-t0<float(XR9[0]):
            J=[]
            for a in AA:
                if P[a] and P[a][0][0]==0: continue
                for _ in range(max(2,64//len(AA))):
                    if P[a] and rnd.random()<.85:
                        b=rnd.choice(P[a][:12]); k=[rnd.choice(list(x)) if rnd.random()<.12 else y for x,y in zip(AXQ,b[2])]; n=b[3] if rnd.random()<.6 else rnd.choice((0,rnd.randrange(1021)))
                    else: k=[rnd.choice(list(x)) for x in AXQ]; n=rnd.choice((0,rnd.randrange(1021)))
                    if a in Z: k[6]=0
                    j=(a,tuple(k),n)
                    if j not in seen: seen.add(j); J.append(j)
            if not J: break
            for r in ex.map(g,enumerate(J)):
                P[r[1]].append(r)
                if r[0]==0: open(S+'/qs_%s.cpp'%r[1][:8],'w').write(src2(*r[1:]))
            for a in AA: rnd.shuffle(P[a]); P[a].sort(key=lambda r:r[0]); P[a]=P[a][:40]
    for a in AA: open(S+'/q4_%s.txt'%a,'w').write('\n'.join(map(repr,P[a]))); print(*P[a][0]); P[a][0][0]>9000 and print(getattr(qgo,'ERRQ','') or comp(9998,src2(*P[a][0][1:]) or src2(a,('dij','ij','ge','dw','d','i',0,0,'-',0,'-',0,'-'),0)))
