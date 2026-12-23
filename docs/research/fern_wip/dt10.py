import dtt
from dt9 import *
import itertools
AR=EX('00bc3750')+'static inline void dec(volatile int* n) { --*n; }\nstatic inline void inc(volatile int* n) { ++*n; }\nstatic inline int get(volatile int* n) { return *n; }\nextern "C" void fn_000f3500(void*, void*, u32);\n'
ITS={'a':'struct Arr { void* p; ~Arr() { if (p) { fn_00bc3750(p); p = 0; } } };\nstruct It { int k; Arr a; };\n',
'b':'struct Arr { void* p; void free() { if (p) { fn_00bc3750(p); p = 0; } } ~Arr() { free(); } };\nstruct It { int k; Arr a; ~It() {} };\n',
'c':'struct It { int k; void* p; ~It() { free(&p); } static void free(void** q) { if (*q) { fn_00bc3750(*q); *q = 0; } } };\n',
'd':'struct Arr { void* p; void free() { if (p) { fn_00bc3750(p); p = 0; } } ~Arr() { free(); } };\nstruct It { int k; Arr a; ~It() { a.free(); } };\n'.replace('~Arr() { free(); } ','')}
BKS={'m':'struct Bk { int n; It e; void operator delete(void* p) { fn_000f3500(0, p, 12); } };\n',
'x':'struct Bk { int n; char b[8]; It* get() { return (It*)b; } ~Bk() { get()->~It(); } void operator delete(void* p) { fn_000f3500(0, p, 12); } };\n',
'y':'struct Bk { int n; int b[2]; ~Bk() { It* q = (It*)(this + 0 ? (char*)this + 4 : 0); q->~It(); } void operator delete(void* p) { fn_000f3500(0, p, 12); } };\n',
'z':'struct Bk { int n; It e; };\nstatic inline void kill(Bk* b) { It* q = &b->e; q->~It(); fn_000f3500(0, b, 12); }\n'}
RF={'p':'if (p) { dec(&p->n); if (get(&p->n) == 0) DEL(p); p = 0; }','q':'Bk* q = p; if (q) { dec(&q->n); if (get(&q->n) == 0) DEL(q); p = 0; }'}
for i,b,r in itertools.product(ITS,BKS,RF):
    k=i+b+r; f=RF[r]; f=re.sub(r'DEL\((\w)\)',r'kill(\1)' if b=='z' else r'delete \1',f)
    print(k,end=' ')
    D('0052f048',AR+ITS[i]+BKS[b]+'struct Ref { Bk* p; void free() { '+f+' } ~Ref() { free(); } };\nstruct D { Ref r; ~D(); };\nD::~D() {}\n',D1,k='')
