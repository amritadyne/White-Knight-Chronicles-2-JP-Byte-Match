import l3; from l3 import *
from pure import pure
F.clear()
x='00b0ca50'
for c in ('1cC0','1dF0','2dF0','1aC0'):
    s=pure(mk(x,int(c[0]),c[1],c[3],c[2]))
    V=F.setdefault(x,[])
    V.append((c,s))
    nf=re.sub(r'(void fn_00b2e380\(void\*, u32\));',r'\1 throw();',s); V.append((c+'nofree',nf))
    na=re.sub(r'(fn_00b2e4dc\(u32, u32\));',r'\1 throw();',s); V.append((c+'noalloc',na))
    V.append((c+'spec',s.replace('Rx* f(T* t, const char* s) {','Rx* f(T* t, const char* s) throw();\nRx* f(T* t, const char* s) throw() {')))
    V.append((c+'nt',s.replace('(const char*, const char*) throw() __attribute__((pure))','(const char*, const char*) __attribute__((pure))')))
    V.append((c+'dt',s.replace('~Bf() {','~Bf() throw() {')))
    V.append((c+'try',s.replace('static inline bool lt(const char* a, const char* b) {','static inline bool lt(const char* a, const char* b) throw() {')))
    V.append((c+'nl',s.replace('fn_00bc8710(const char*) throw() __attribute__((pure))','fn_00bc8710(const char*) __attribute__((pure))')))
    V.append((c+'cp',s.replace('fn_00bc87a0(char*, const char*) throw()','fn_00bc87a0(char*, const char*)')))
flags(['-O3'])
for x in F: go(x,F[x],40,60)
