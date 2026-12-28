import bat,os,re,subprocess
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; FL=['-O3','-fno-strict-aliasing','-fno-exceptions']; B_='tools/ppu-gcc/'
PRE='''#include "wkc2.h"
struct hkBool { char v; hkBool() {} hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
'''
def comp(k,s,fl=FL):
    b=S+'/tdir/q%d_%d'%(os.getpid(),k); open(b+'.cpp','w').write(s)
    r=subprocess.run([B_+'bin/ppu-lv2-g++','-B'+B_+'libexec/gcc/ppu-lv2/4.1.1/','-B'+B_+'bin/ppu-lv2-','-Iinclude']+fl+['-c','-o',b+'.o',b+'.cpp'],capture_output=True,text=True)
    if r.returncode: return r.stderr[:500]
    d=bat.dump(b+'.o'); os.remove(b+'.o'); os.remove(b+'.cpp')
    m=re.search(r'<(\.\w*quickSortRecursive\w*)>:\n(.*?)(?=\n\n|\Z)',d,re.S); L=bat.parse(m[2])
    o=bat.norm(L); 
    while o and o[-1] in('nop',): o.pop()
    return m[1],o
def body(less1,less2,st):
    return '''template <class T, class L> void quickSortRecursive(T* a, int d, int h, L less) { int i, j;
begin: i = h; j = d; { T m = a[(d + h) >> 1];
  do { while (%s) j++; while (%s) i--; if (i >= j) { if (i != j) { %s } i--; j++; } } while (j <= i); }
  if (d < i) quickSortRecursive(a, d, i, less); if (j < h) { d = j; goto begin; } }
'''%(less1,less2,st)
BD=body('less(a[j], m)','less(m, a[i])','T e = a[i]; a[i] = a[j]; a[j] = e;')
def inst(T,O): return 'template void quickSortRecursive<%s, %s>(%s*, int, int, %s);\n'%(T,O,T,O)
def go(a,V,N=None,show=600,fl=FL):
    T=bat.target(a)
    with ThreadPoolExecutor(4) as ex: R=list(ex.map(lambda q:comp(q[0],q[1],fl),enumerate(V)))
    r=[(9999 if isinstance(x,str) else bat.sc(T,x[1])) for x in R]; print(a,len(T),[(r[i],'' if isinstance(R[i],str) else len(R[i][1]),(N or range(len(V)))[i]) for i in sorted(range(len(r)),key=lambda i:r[i])[:12]])
    k=min(range(len(r)),key=lambda i:r[i])
    if r[k]==9999: print(R[k])
    elif r[k] and show: bat.show(a,R[k][1],show)
    return r,R
