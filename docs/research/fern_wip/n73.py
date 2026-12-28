from n65 import *
s=open(S+'/ty/00bde764_016.cpp').read(); J=[]
def st(f,x,n):
    q=swd.compf('fn_00bde764',n,x,f)
    if q=='x': return 'x'
    I=q[1]; i=[k for k,y in enumerate(I) if 'stvx' in y][0]
    return bat.sc(T,I),[y for y in I[i-22:i+2] if re.match(r'li r\d+,0$',y)]
for f in ([],['-fexceptions'],['-fno-cse-follow-jumps'],['-fno-gcse'],['-fno-cse-skip-blocks'],['-fno-rerun-cse-after-loop'],['-O1'],['-O3'],['-fno-tree-dominator-opts'],['-fno-tree-vrp'],['-fno-tree-dom'],['-fno-expensive-optimizations'],['-fno-thread-jumps'],['-fno-tree-ter'],['-fno-tree-sra'],['-fno-strict-aliasing'],['-fno-schedule-insns']):
    print(f,st(['-O2','-fno-exceptions','-fpermissive']+f,s,5))
V=[('cok','he3(p)','(p->b_ || p->c_ ? 0 : 1)'),('neg','he3(p)','!(p->b_ != 0 || p->c_ != 0)'),('not','he3(p)','!hx(p)'),('int','he3(p)','hi(p)'),('u32','he3(p)','hu(p)'),('early','he3(p)','ho(p)'),('l','he3(p)','hl(p)'),('or','he3(p)','((u32)p->b_ | (u32)p->c_) == 0'),('s','he3(p)','hs(p)')]
s=s.replace('extern "C" int fn_00bde764','''static inline bool hx(P* t) { return t->b_ || t->c_; }
static inline int hi(P* t) { if (t->b_) return 0; if (t->c_) return 0; return 1; }
static inline bool hu(P* t) { return (u32)t->b_ == 0 && (u32)t->c_ == 0; }
static inline bool ho(P* t) { if (t->b_ || t->c_) return false; return true; }
static inline bool hl(P* t) { bool r = true; if (t->b_) r = false; if (t->c_) r = false; return r; }
static inline bool hs(P* t) { bool r = false; if (!t->b_ && !t->c_) r = true; return r; }
extern "C" int fn_00bde764''')
for n,a,b in V: print(n,st(['-O2','-fno-exceptions','-fpermissive'],s.replace('&& he3(p)','&& '+b),6))
import difflib
print('=====')
for n in ('hl','hi'):
    x=s.replace('&& he3(p)','&& %s(p)'%n); open(S+'/bdm_%s.cpp'%n,'w').write(x)
    I=swd.compf('fn_00bde764',6,x,['-O2','-fno-exceptions','-fpermissive'])[1]
    print('##',n); print('\n'.join(list(difflib.unified_diff(T,I,n=1,lineterm=''))[2:75]))
