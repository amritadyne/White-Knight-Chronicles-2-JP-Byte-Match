exec(open(__import__('os').environ['S']+'/h138.py').read().split('# 437914')[0])
import re
T={}
W='#include "wkc2.h"\nstruct Value { int type, value; };\nstruct Rec { u32 w[4]; };\nstruct M_ { int state; char p[212]; u32 heap; int n; u32 x; Rec* list; };\nextern M_* M;\nextern "C" { int fn_00041b4c(Value*); void* fn_0037a39c(u32, int); void* fn_00031c3c(void*, u32, int, int); void* fn_00bc2f30(void*, int, u32); }\n'
AL=['template <class T> static inline T* alloc_n(void* h, int n) { u32 s = n * sizeof(T); if (s == 0) return 0; T* p = (T*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(p, 0, s); return p; }\n#define SET M->list = alloc_n<Rec>(h, n);\n',
'template <class T> static inline void alloc_n(T*& d, void* h, int n) { u32 s = n * sizeof(T); if (s == 0) { d = 0; return; } d = (T*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(d, 0, s); }\n#define SET alloc_n(M->list, h, n);\n',
'#define SET if (n * 16 == 0) M->list = 0; else { M->list = (Rec*)fn_00031c3c(h, n * 16, 16, 0); fn_00bc2f30(M->list, 0, n * 16); }\n',
'#define SET if (n == 0) M->list = 0; else { M->list = (Rec*)fn_00031c3c(h, n * 16, 16, 0); fn_00bc2f30(M->list, 0, n * 16); }\n',
'#define SET if (n) { M->list = (Rec*)fn_00031c3c(h, n * 16, 16, 0); fn_00bc2f30(M->list, 0, n * 16); } else { M->list = 0; }\n',
'#define SET u32 s = n * 16; if (s) { M->list = (Rec*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->list, 0, s); } else { M->list = 0; }\n',
'static inline void* get(void* h, u32 s) { if (s == 0) return 0; return fn_00031c3c(h, s, 16, 0); }\n#define SET u32 s = n * 16; M->list = (Rec*)get(h, s); if (s) fn_00bc2f30(M->list, 0, s);\n']
B=['if (M->heap == 0) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; int n = fn_00041b4c(a); M->n = n; SET M->state = 0; return 1;','if (M->heap != 0) { void* h = fn_0037a39c(M->heap, 0); if (h) { int n = fn_00041b4c(a); M->n = n; SET M->state = 0; return 1; } } return 0;','if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; u32 n = M->n = fn_00041b4c(a); SET M->state = 0; return 1;','if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; M->n = fn_00041b4c(a); int n = M->n; SET M->state = 0; return 1;']
for (i,a),(j,b),h in itertools.product(enumerate(AL),enumerate(B),('u32','void*')):
    m=re.search(r'#define SET (.*)\n',a); a2=a.replace(m[0],'')
    T[f'{i}{j}{h[0]}']=W.replace('u32 heap',h+' heap')+a2+'extern "C" int fn_00478104(Value* a) { '+b.replace('SET',m[1]).replace('(M->heap, 0)','((u32)M->heap, 0)')+' }\n'
sv(0x478104,T,5)
