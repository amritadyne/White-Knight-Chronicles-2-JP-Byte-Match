import sys; VR9=sys.argv[1:]; sys.argv=['x','1']
from qp2 import *; import itertools
from concurrent.futures import ThreadPoolExecutor
AL='T m __attribute__((aligned(16)));'
SW={'i':('template <class T> static inline void sw(T* a, int i, int j) { T e = a[i]; a[i] = a[j]; a[j] = e; }\n','sw(a, i, j);'),
'r':('template <class T> static inline void sw(T& a, T& b) { T e = a; a = b; b = e; }\n','sw(a[i], a[j]);'),
'd':('','T e = a[i]; a[i] = a[j]; a[j] = e;'),'x':('','T& x = a[i]; T e = x; x = a[j]; a[j] = e;'),
'p':('template <class T> static inline void sw(T* a, int i, int j) { T* x = a + i; T* y = a + j; T e = *x; *x = *y; *y = e; }\n','sw(a, i, j);')}
OD={'dij':'int i, j; '+AL,'dji':'int j, i; '+AL,'mij':AL+' int i, j;'}
IN={'ij':'i = h; j = d; m = a[(d + h) >> 1];','ji':'j = d; i = h; m = a[(d + h) >> 1];','m':'m = a[(d + h) >> 1]; i = h; j = d;','c':'i = h; j = d; int c = (d + h) >> 1; m = a[c];'}
CO={'ge':'if (i >= j) { if (i != j) { SW } i--; j++; }','le':'if (j <= i) { if (j != i) { SW } j++; i--; }','gb':'if (i < j) break; if (i != j) { SW } i--; j++;','ge2':'if (i >= j) { if (i != j) { SW } j++; i--; }'}
TL={'g':('begin: ','if (j < h) { d = j; goto begin; }'),'dw':('do { ','if (d < i) @; d = j; } while (d < h);'),'g2':('begin: ','if (j >= h) return; d = j; goto begin;'),'dj':('do { ',' d = j; } while (j < h);'),'r':('','if (j < h) quickSortRecursive(a, j, h, less);')}
ED={'d':('do { ','} while (j <= i);'),'d2':('do { ','} while (i >= j);'),'w':('while (j <= i) { ','}')}
def form(k):
    o,n,c,t,e,w=k; t0,t1=TL[t]; e0,e1=ED[e]; t1=t1.replace('if (d < i) @;','')
    return SW[w][0]+'template <class T, class L> inline void quickSortRecursive(T* a, int d, int h, L less) { %s %s%s %swhile (less(a[j], m)) j++; while (less(m, a[i])) i--; %s%s if (d < i) quickSortRecursive(a, d, i, less); %s }\n'%(OD[o],t0,IN[n],e0,CO[c].replace('SW',SW[w][1]),e1,t1)
KS=list(itertools.product(OD,IN,CO,TL,ED,SW))
import qt
def src(a,k,n):
    if a not in Z:
        k,op=k[:6],k[6] if len(k)>6 else 0; d,e=qt.X[a]
        if op>=10: d=qt.BM+d; op-=10
        d+='struct O { inline %s { %s } };\n'%(qt.OP[op],e)
        return PRE+d+''.join('extern int d%d;'%z for z in range(n))+'\n'+form(k)+Q
    k=k[:6]; d,sig=Z[a]; pre=PRE
    return pre+d+''.join('extern int d%d;'%z for z in range(n))+'\n'+form(k)+Q.replace('O()','cmpf').replace('void ff',sig+'\nvoid ff')
if __name__=='__main__':
    import random,time; rnd=random.Random(int(VR9[1])); t0=time.time(); AA=VR9[2:]; T={a:bat.target(a) for a in AA}; D={}
    AXQ=(OD,IN,CO,TL,ED,SW,[x+10*y for x in range(len(qt.OP)) for y in (0,1)]); KS=[tuple(rnd.choice(list(x)) for x in AXQ) for _ in range(20000)]
    def g(j):
        q,(a,k,n)=j; r=comp(q,src(a,k,n)); return (9999 if isinstance(r,str) else bat.sc(T[a],r[1])),a,k,n
    B={a:(9999,) for a in AA}
    with ThreadPoolExecutor(4) as ex:
        while time.time()-t0<float(VR9[0]):
            J=[(a,rnd.choice(KS) if rnd.random()<.5 or len(B[a])==1 else tuple(rnd.choice(list(x)) if rnd.random()<.2 else y for x,y in zip(AXQ,B[a][2])),rnd.choice((0,rnd.randrange(1021)))) for a in AA for _ in range(max(1,48//len(AA)))]
            for r in ex.map(g,enumerate(J)):
                if r[0]<B[r[1]][0]: B[r[1]]=r
                if r[0]==0: open(S+'/qs_%s.cpp'%r[1],'w').write(src(*r[1:]))
    for a in AA: print(*B[a])
