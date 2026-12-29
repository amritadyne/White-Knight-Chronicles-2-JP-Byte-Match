"""ehd.py ADDR...: write and check destructors of classes with template containers (pointer, count) and EH cleanup.
Reads offsets, element sizes and which neighbours share an element type from the listing."""
import sys,re,subprocess,os
S=os.environ['S']
def gen(a):
    t=subprocess.run(['sh',S+'/v.sh',a],capture_output=True,text=True).stdout
    t=t.split('mtlr r0',1)[0]
    ins=[x.split(': ')[-1].strip() for l in t.split('\n')[1:] for x in l.split(';')]
    M=[];cur=None;same=[]
    for k,x in enumerate(ins):
        m=re.match(r'lwzu r3,(\d+)\((r\d+)\)',x)
        if m:
            if M:
                pr=M[-1]['r']; j=k-1; A=False
                while j>=0 and not ins[j].startswith('bl ') and not ins[j].startswith('beq'):
                    if ins[j]=='stw r0,0(%s)'%pr: A=True
                    j-=1
                M[-1]['same']=A
            M.append(dict(off=int(m[1]),r=m[2],k=None))
        m=re.match(r'rlwinm r4,r4,(\d+),0,(\d+)',x)
        if m and M and M[-1]['k'] is None: M[-1]['k']=1<<int(m[1])
        m=re.match(r'mulli r4,r4,(\d+)',x)
        if m and M and M[-1]['k'] is None: M[-1]['k']=int(m[1])
    if not M: return None
    for m in M:
        if m['k'] is None: m['k']=1
    d0=[int(re.match(r'li r4,(\d+)',ins[i-1])[1]) for i,x in enumerate(ins) if x=='bl 00b2dfdc' and re.match(r'li r4,(\d+)',ins[i-1])]
    g=0
    for i,m in enumerate(M):
        m['g']=g
        if not m.get('same'): g+=1
    M=M[::-1]
    o0=M[0]['off']; mem='';p=o0
    for i,m in enumerate(M):
        if m['off']>p: mem+='u32 g%d[%d]; '%(i,(m['off']-p)//4)
        mem+='Pn_%s<El_%s<%d, %d> > m%d; '%(a,a,m['k'],m['g'],i); p=m['off']+8
    sym='_ZN15stub_T_%s%sEv'%(a,'D0' if d0 else 'D1')
    return '''extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); }
template <int K, int J> struct El_%(a)s { char c[K]; };
template <class E> struct Pn_%(a)s { E* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * sizeof(E)); p = 0; n = 0; } ~Pn_%(a)s() { clr(); } };
struct stub_C_%(a)s { virtual ~stub_C_%(a)s();%(z)s };
__attribute__((noinline)) stub_C_%(a)s::~stub_C_%(a)s() { stub_any(); }
struct stub_T_%(a)s : stub_C_%(a)s { %(m)svirtual ~stub_T_%(a)s();%(d)s };
stub_T_%(a)s::~stub_T_%(a)s() {}
// as .%(s)s %(a)s
'''%dict(a=a,m=mem,s=sym,z=' int z[%d];'%((o0-4)//4) if o0>4 else '',d=' void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, %d); }'%d0[0] if d0 else '')
for a in sys.argv[1:]:
    s=gen(a)
    if not s: print(a,'no'); continue
    f='build/try/ehd_%s.cpp'%a; open(f,'w').write(s)
    r=subprocess.run(['python3','tools/try.py',f,'-O2'],capture_output=True,text=True); print((r.stdout+r.stderr).split('\n')[0][:120],flush=True)
    open(S+'/ehd/%s.cpp'%a,'w').write(s)
