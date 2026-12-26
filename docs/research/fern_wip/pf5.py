import pf4
from pf4 import *
F.clear()
a='00ae1f48'; F[a]=[]
HU=H.replace('extern "C" { void* fn_00bcdd60(const void*, const void*,','extern "C" { @T fn_00bcdd60(const void*, const void*,')
for T in ('void*','u32'):
 for P2 in ('char*','u32'):
  for lp in ('u32 n = t->n; P q = p; for (u32 i = 0; i != n; i++) { r = q; if (fn_00bcdc70((void*)r, k, 16) == 0) goto end; q = r + t->es; } r = 0;','u32 n = t->n; P q = p; r = 0; for (u32 i = 0; i != n; i++) { P c = q; if (fn_00bcdc70((void*)c, k, 16) == 0) { r = c; break; } q = c + t->es; }','u32 n = t->n; u32 i = 0; for (P q = p; i != n; q = r + t->es) { r = q; i++; if (fn_00bcdc70((void*)r, k, 16) == 0) goto end; } r = 0;'):
   for g in ('if (unlikely(p == 0)) r = 0; else','if (unlikely(p == 0)) { r = 0; goto end; }'):
    for xx in ('K x = *k;','K xx[2]; K& x = xx[0]; x = *k;'):
     F[a].append(HU.replace('@T',T)+'typedef %s P;\n'%P2+'P f(T* t, P p, const K* k) { P r; '+g+' if (t->srt) { '+xx+' r = (P)fn_00bcdd60(&x, (void*)p, t->n, t->es, fn_00ae2110); } else { '+lp+' } end: return r; }')
if __name__=='__main__': run(1000)
