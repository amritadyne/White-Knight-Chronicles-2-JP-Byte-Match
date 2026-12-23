import re
exec(open(__import__('os').environ['S']+'/h138.py').read().split('# 437914')[0])
T={}
for R in ('int','bool','u32','void*'):
  for K,ks in (('u32','n * sizeof(Rec)'),('int','n * sizeof(Rec)')):
    for own in ('','u32 s = n * sizeof(Rec); '):
      sz='s' if own else ks
      for end in ('','return 1;'):
        for he in ('void*','u32'):
          for nt in ('u16','short'):
            W=f'#include "wkc2.h"\nstruct Value {{ int type, value; }};\nstruct Rec {{ u32 w[2]; }};\nstruct M_ {{ {he} heap; u32 p[2]; Rec* list; {nt} n, cur; }};\nextern M_* M;\nextern "C" {{ int fn_00041b4c(Value*); void* fn_0037a39c({he}, int); void* fn_00031c3c(void*, u32, int, int); void* fn_00bc2f30(void*, int, u32); }}\n'
            T[f'{R}|{K}|{own}|{end}|{he}|{nt}']=W+f'extern "C" {R} fn_0045d908(Value* a) {{ if (M->heap == 0) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; {K} n = fn_00041b4c(a); {own}M->list = (Rec*)fn_00031c3c(h, {sz}, 16, 0); fn_00bc2f30(M->list, 0, {sz}); M->cur = 0; M->n = n; {end} }}\n'
sv(0x45d908,T,8)
