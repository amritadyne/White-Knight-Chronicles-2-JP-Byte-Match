# q4.py STEP: knobs of the template for the four functions with a hkBool(*)(T*, T*) comparison, scored together
import sys; st=int(sys.argv[1]); sys.argv=['x']
from qp2 import *
A4=['00cc1b40','00e2e1e0','00ee1f48','00ee2568']; T4=[bat.target(a) for a in A4]
AL='T m __attribute__((aligned(16)));'
SW={'pl':E,'x':'T& x = a[i]; T e = x; x = a[j]; a[j] = e;','swg':'sw(a, i, j);'}
sg='template <class T> static inline void sw(T* a, int i, int j) { T e = a[i]; a[i] = a[j]; a[j] = e; }\n'
def form(dec,ini,sw,lp):
    d={'i':'int i;','j':'int j;','m':AL,'k':'int i, j;','l':'int j, i;'}
    I='i = h; j = d;' if ini=='ij' else 'j = d; i = h;'
    if lp=='do': o,t='do { %s'%I,'d = j; } while (j < h); }'
    else: o,t='begin: %s'%I,'if (j < h) { d = j; goto begin; } }'
    return (sg if sw=='swg' else '')+'''template <class T, class L> inline void quickSortRecursive(T* a, int d, int h, L less) { %s
%s { m = a[(d + h) >> 1];
  do { while (less(a[j], m)) j++; while (less(m, a[i])) i--; if (i >= j) { if (i != j) { %s } i--; j++; } } while (j <= i); }
  if (d < i) quickSortRecursive(a, d, i, less); %s
'''%(' '.join(d[c] for c in dec),o,SW[sw],t)
if __name__=='__main__':
    p,q,pre=bld(*Z['00cc1b40'],'@')
    best={a:[] for a in A4}
    for dec in ('km','mk','lm','ml','imj','jmi'):
        for ini in ('ij','ji'):
            for sw in ('pl','swg'):
                f=form(dec,ini,sw,'do'); V=[pre+p+''.join('extern int d%d;'%k for k in range(n))+'\n'+q.replace('@',f) for n in range(0,1021,st)]
                with ThreadPoolExecutor(4) as ex: R=list(ex.map(lambda z:comp(*z),enumerate(V)))
                o=[]
                for a,t in zip(A4,T4):
                    s=[bat.sc(t,r[1]) for r in R]; k=min(range(len(s)),key=lambda i:s[i]); o.append((s[k],k*st))
                    if s[k]==0 and not os.path.exists(S+'/qs_%s.cpp'%a): open(S+'/qs_%s.cpp'%a,'w').write(V[k]); 
                print(dec,ini,sw,o,flush=True)
