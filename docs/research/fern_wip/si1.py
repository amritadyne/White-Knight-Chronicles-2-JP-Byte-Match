import subprocess,itertools,sys
import bat
B='''typedef u32 sz_; extern "C" { bool fn_00bcde30(void*, u32, bool); void fn_00bc8190(void*); void fn_00bc8050(void*); void fn_00bc8060(void*); void fn_00bc8070(void*); void fn_00bc8080(void*); }
static inline void as(char& a, const char& b) { a = b; } static inline void as2(char* a, u32 n, char c) { __builtin_memset(a, c, n); }
struct Sv { @AL }; struct St : Sv { @UN sz_ n; sz_ rs; char* mp() { @MP } void eos(sz_ k) { @EO } void tidy(bool b) { if (!b) ; else if (16 <= rs) fn_00bc8190(pt); rs = 15; eos(0); }
 void cha(sz_ o, sz_ k, char c) { if (k == 1) as(*(mp() + o), c); else as2(mp() + o, k, c); } St& asg(sz_ k, char c) { @BG if (fn_00bcde30(@TW, k, false)) { @CH eos(k); } return *this; } @CT ~St() { tidy(true); } };
struct Ia { char c; Ia() { fn_00bc8050(this); } ~Ia() { fn_00bc8080(this); } }; struct Ib { char c; Ib() { fn_00bc8060(this); } ~Ib() { fn_00bc8070(this); } };
static Ia ia; static Ib ib; @SS 
'''
o={'@UN':['union { char bf[16]; char* pt; };'],'@BG':['char* z = bf; ','char* const z = &bf[0]; ','typedef char C16[16]; C16& z = bf; '],'@SS':['static St ss(1, 47);','static St ss = St(1, 47);','static St ss(ks); '][:2],'@AL':['u32 al;'],'@MP':['return 16 <= rs ? pt : bf;','return 16 <= rs ? pt : &bf[0];','if (16 <= rs) return pt; return bf;','return @u.x();','char* q = bf; if (16 <= rs) q = pt; return q;'][:3]+['char* q = bf; if (16 <= rs) q = pt; return q;'],'@TW':['this','(void*)(Sv*)this'],'@EO':['as(mp()[n = k], char());','char z = 0; as(mp()[n = k], z);','n = k; as(mp()[k], char());','as(*(mp() + (n = k)), char());','mp()[n = k] = 0;','n = k; mp()[k] = 0;','char z = 0; mp()[n = k] = z;'],'@CH':['mp()[0] = c;','as(*mp(), c);','*(16 <= rs ? pt : (char*)z) = c;','as2(mp(), 1, c);','cha(0, k, c);','*(mp() + 0) = c;'],'@CT':['St(sz_ k, char c) { tidy(false); asg(k, c); }','St(sz_ k, char c) { rs = 15; n = 0; bf[0] = 0; asg(k, c); }','St(sz_ k, char c) { rs = 15; eos(0); asg(k, c); }']}
C=[]
import random; random.seed(int(sys.argv[1])); A=list(itertools.product(*o.values())); random.shuffle(A)
for c in A[:150]:
    s=B
    for k,v in zip(o,c): s=s.replace(k,v)
    C.append(bat.PRE+s+'// as ._Z41__static_initialization_and_destruction_0ii 00ae67fc\n')
from concurrent.futures import ThreadPoolExecutor
def t(i):
    f='build/try/si%d.cpp'%i; open(f,'w').write(C[i]); r=subprocess.run(['python3','tools/try.py',f,'-O2','-d'],capture_output=True,text=True); o_=r.stdout+r.stderr; return 'error' if 'error' in o_ else 0 if 'MATCH' in o_ else sum(1 for l in o_.split('\n') if l[:1] in '~!')
with ThreadPoolExecutor(4) as p: R=list(p.map(t,range(len(C))))
for r,i in sorted(((r,i) for i,r in enumerate(R) if r!='error'),key=lambda x:-x[0])[-3:]: print(i,r)
import shutil; shutil.copy('build/try/si%d.cpp'%i,'build/try/sib.cpp')
