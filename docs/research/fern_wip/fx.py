"""fx.py: write a function as a few variants; externs get the right form (nop or not) from the original."""
import bat,re,sys,os,itertools,pad,time
from stl import stf
S=os.environ['S']; F={}
P='#define likely(x) __builtin_expect(!!(x), 1)\n#define unlikely(x) __builtin_expect(!!(x), 0)\n'
AT='''#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
'''
AT+='''static inline bool casb(volatile u32* p, u32 o, u32 n) { do { if (__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }
struct Av { volatile u32 v; u32 get() const { u32 r = v; __isync(); return r; } };
'''
VA='typedef __builtin_va_list va_list;\n#define va_start(a, b) __builtin_va_start(a, b)\n#define va_end(a) __builtin_va_end(a)\n#define va_arg(a, b) __builtin_va_arg(a, b)\n'
TB='''static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
'''
_c={}
def calls(a):
    if a not in _c:
        T=bat.parse(bat.dump('orig/EBOOT.elf',int(a,16),int(a,16)+4*len(bat.target(a))+240)); d={}
        for (x,t),(y,u) in zip(T,T[1:]):
            m=re.match(r'b(l?) (?:0x)?([0-9a-f]+)',t)
            if m and not (int(a,16)<=int(m[2],16)<int(a,16)+4*len(bat.target(a))): d.setdefault('%08x'%int(m[2],16),bool(m[1]) and (u.startswith('nop') or u.startswith('ld r2,40')))
        _c[a]=d
    return _c[a]
def X(a,*D):
    "declarations 'ret fn_addr(types)' in the form that a's calls need"
    o=''
    for d in D:
        m=re.match(r'(.*?[ *])(\w+)\((.*)\)$',d); n=re.sub('^fn_','',m[2]); same=calls(a).get(n) is False
        o+=stf(m[1].strip(),m[2],[x.strip() for x in m[3].split(',')] if m[3] and '...' not in m[3] else [])if same and m[3] and '...' not in m[3] else ('extern "C" { static __attribute__((noinline)) %s%s() { stub_any(); %s} }\n'%(m[1],m[2],'' if m[1].strip()=='void' else '%s r; __asm__("" : "=r"(r)); return r; '%m[1]) if same and not m[3] else 'extern "C" %s;\n'%d)
    return o
def V(t,*alts):
    "all combinations: @0 @1 ... in t replaced by alts[i]"
    out=[]
    for c in itertools.product(*alts):
        s=t
        for i,x in enumerate(c): s=s.replace('@%d'%i,x)
        out.append(s)
    return out
def add(a,srcs): F.setdefault(a,[]).extend([srcs] if isinstance(srcs,str) else srcs)
def run(n=600,only=None):
    for a in (only or sys.argv[1:] or F):
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        L=list(dict.fromkeys(F[a]))
        try:
            r,o=bat.sweep_(a,[x+('\n// as ._Z1f 0' if '// as' not in x else '') for x in L],n)
            open('build/try/fx1_%s.cpp'%a,'w').write(L[o[0]])
            if r[o[0]]==0:
                for i in o[:3]:
                    if r[i]==0 and pad.solve(a,L[i],quiet=True): break
        except Exception as e: print(a,'ERR',repr(e)[:300])
