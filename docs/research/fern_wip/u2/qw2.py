# qw2.py SECS SEED ADDR...: quicksort forms with wrapper depth on swap, middle, compare and the outer function
import sys; XR9=sys.argv[1:]; sys.argv=['x','1']
import qgo; from qgo import *
import random,time
def chain(name,sig,args,ret,d,tp='class T'):
    r='' ; 
    for i in range(1,d+1): r+='template <%s> static inline %s %s%d(%s) { %s%s%s(%s); }\n'%(tp,ret,name,i,sig,'' if ret=='void' else 'return ',name,'' if i==1 else str(i-1),args)
    return r
WX=dict(sd=range(6),ms=('-','h','s','hs'),lt=range(4),ij=('-','v','k'),q=range(4),nd=('-','a','b','c'))
def form2(k,x):
    f=form(k[:6]); sd,ms,lt,ij,q,nd=x; w=k[5]; tl='class T, class L'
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
    q_=''
    r=pre+'template <class T, class L> inline void quickSortRecursive'+body
    return r,q
def src2(a,k,n):
    r=form2(k[:6],k[7:]); 
    if r is None: return None
    r,q=r; op=k[6]
    if a in Z: d,sig=Z[a]; qq=Q.replace('O()','cmpf').replace('void ff',sig+'\nvoid ff')
    else:
        d,e=qt.X[a]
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
        r=comp(q,s); return (9999 if isinstance(r,str) else bat.sc(T[a],r[1])),a,k,n
    for a in AA:
        f=S+'/q2_%s.txt'%a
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
                if r[0]==0: open(S+'/qs_%s.cpp'%r[1],'w').write(src2(*r[1:]))
            for a in AA: rnd.shuffle(P[a]); P[a].sort(key=lambda r:r[0]); P[a]=P[a][:40]
    for a in AA: open(S+'/q2_%s.txt'%a,'w').write('\n'.join(map(repr,P[a]))); print(*P[a][0])
