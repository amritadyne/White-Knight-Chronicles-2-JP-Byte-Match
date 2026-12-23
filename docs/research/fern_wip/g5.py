import g4; from g4 import *
from chain import *
b=[s for l,s in L if l=='a0e2'][0]; e0=[s for l,s in L if l=='a0e0'][0]
V=[]
for n,s in (('i',b),('p',e0)):
    V+=[(n+'0',s),(n+'pd',s.replace(PLN,PLN+'inline void operator delete(void*, void*) {}\n').replace('*q = x;','new (q) T(x);')),
    (n+'thr',s.replace('void* fn_00b2e4dc(u32, u32);','void* fn_00b2e4dc(u32, u32) throw();')),
    (n+'mc',s.replace('void fn_00bc8580(void*, const void*, u32);','void fn_00bc8580(void*, const void*, u32) throw();')),
    (n+'all',s.replace('void* fn_00b2e4dc(u32, u32);','void* fn_00b2e4dc(u32, u32) throw();').replace('void fn_00bc8580(void*, const void*, u32);','void fn_00bc8580(void*, const void*, u32) throw();').replace('void fn_00b2e380(void*, u32);','void fn_00b2e380(void*, u32) throw();')),
    (n+'nx',s.replace('*q = x;','new (q) T(x);')),
    (n+'pth',s.replace('*q = x;','new (q) T(x);').replace('void* p) { return p; }','void* p) throw() { return p; }')),
    (n+'tmp',s.replace('void push(const T& x) {','struct Gd { u32 k; Gd() : k(0) {} ~Gd() { if (k) stub_any(); } }; void push(const T& x) { Gd g;')),
    (n+'gd',s.replace('void push(const T& x) {','struct Gd { ~Gd() {} }; void push(const T& x) { Gd g;')),
    (n+'cp',s.replace('const E& e) { t->push(e);','const E& e) { t->push(E(e));')),
    (n+'thf',s.replace('const E& e) { t','const E& e) throw() { t')),
    (n+'try',s.replace('{ t->push(e); }','{ try { t->push(e); } catch (...) { throw; } }')),
    (n+'cat',s.replace('{ t->push(e); }','{ try { } catch (...) { } t->push(e); }')),
    (n+'cat2',s.replace('new (q) T(x);','*q = x;').replace('*q = x;','try { *q = x; } catch (...) { }')),
    ]
if __name__=='__main__':
    for f in (['-O3'],['-O3','-g'],['-O3','-fno-exceptions']):
        flags(f); go('00c7a838',V if len(f)==1 else V[:2],30,0)
