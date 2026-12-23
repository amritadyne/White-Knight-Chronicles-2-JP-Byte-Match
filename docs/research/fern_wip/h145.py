import re
exec(open(__import__('os').environ['S']+'/h138.py').read().split('# 437914')[0])
X='extern "C" { int fn_00041b4c(Value*); void* fn_0037a39c(void*, int); void* fn_00031c3c(void*, u32, int, int); void* fn_00bc2f30(void*, int, u32); }\n'
V0='#include "wkc2.h"\nstruct Value { int type, value; };\n'
# (0044da64, 12 bytes)
AL={'ret':('template <class T> static inline T* alloc_n(void* h, u32 n) { u32 s = n * sizeof(T); if (s == 0) return 0; T* p = (T*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(p, 0, s); return p; }\n','M->list = alloc_n<Rec>(h, M->n);'),
'ref':('template <class T> static inline void alloc_n(T*& d, void* h, u32 n) { u32 s = n * sizeof(T); if (s == 0) { d = 0; return; } d = (T*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(d, 0, s); }\n','alloc_n(M->list, h, M->n);'),
'ref2':('template <class T> static inline void alloc_n(T*& d, void* h, u32 s) { if (s == 0) { d = 0; return; } d = (T*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(d, 0, s); }\n','alloc_n(M->list, h, M->n * sizeof(Rec));'),
'mix':('static inline void* get(void* h, u32 s) { if (s == 0) return 0; return fn_00031c3c(h, s, 16, 0); }\n','M->list = (Rec*)get(h, M->n * sizeof(Rec)); if (M->list) fn_00bc2f30(M->list, 0, M->n * sizeof(Rec));'),
'mix2':('static inline void* get(void* h, u32 s) { if (s == 0) return 0; return fn_00031c3c(h, s, 16, 0); }\n','u32 s = M->n * sizeof(Rec); M->list = (Rec*)get(h, s); if (s) fn_00bc2f30(M->list, 0, s);'),
'mix3':('static inline void* get(void* h, u32 s) { if (s == 0) return 0; return fn_00031c3c(h, s, 16, 0); }\nstatic inline void clr(void* p, u32 s) { if (s) fn_00bc2f30(p, 0, s); }\n','u32 s = M->n * sizeof(Rec); M->list = (Rec*)get(h, s); clr(M->list, s);'),
'plain':('','u32 s = M->n * sizeof(Rec); if (s) { M->list = (Rec*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->list, 0, s); } else M->list = 0;'),
'plain0':('','u32 s = M->n * sizeof(Rec); if (s == 0) { M->list = 0; } else { M->list = (Rec*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->list, 0, s); }'),
}
W=V0+'struct Rec { char b[12]; };\nstruct M_ { int a, b; u8 ready; char p[51]; void* heap; int n, cur; Rec* list; };\nextern M_* M;\n'+X
T={}
for k,(h,st) in AL.items():
  for t in ('if (M->n) { %s }','if (M->n > 0) { %s }','if (M->n != 0) { %s }','%s'):
   for ty in ('int n','u32 n'):
    for sz in (0,1):
      st2=st.replace('M->n * sizeof(Rec)','sizeof(Rec) * M->n') if sz else st
      T[f'{k}|{t}|{ty}|{sz}']=W.replace('int n,',ty+'; int')+h+'extern "C" int fn_0044da64(Value* a) { if (!M->heap) return 0; M->n = fn_00041b4c(a); M->cur = 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; '+t%st2+' M->ready = 1; return 1; }\n'
sv(0x44da64,T,5)
print('--'); T={}
h,st=AL['mix2']
for ty in ('u8','bool','char','signed char'):
  for en in ('M->ready = 1; return 1;','return M->ready = 1;','M_* m = M; m->ready = 1; return 1;','M->set(1); return 1;','M->ready = 1; return true;','int r = 1; M->ready = r; return r;'):
    for z in ('if (s) fn_00bc2f30(M->list, 0, s);','if (s) { fn_00bc2f30(M->list, 0, s); }','if (M->list) fn_00bc2f30(M->list, 0, s);'):
     for pure in (0,1):
      for hd in ('if (!M->heap) return 0; ','if (M->heap == 0) return false; '):
        w=W.replace('u8 ready',ty+' ready').replace('Rec* list; }','Rec* list; void set(%s v) { ready = v; } }'%ty)
        s2=st.replace('if (s) fn_00bc2f30(M->list, 0, s);',z)
        c=w+h+'extern "C" int fn_0044da64(Value* a) { '+hd+'M->n = fn_00041b4c(a); M->cur = 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; if (M->n) { '+s2+' } '+en+' }\n'
        if pure: c=c.replace('void* fn_00bc2f30','void fn_00bc2f30')
        T[f'{ty}|{en}|{z}|{pure}|{hd}']=c
sv(0x44da64,T,5)
