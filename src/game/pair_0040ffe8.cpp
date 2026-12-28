#include "wkc2.h"
#include <altivec.h>
struct S { u32 z; int k; }; typedef vector float V; struct Q { V v; void z(V x) { v = vec_sld(v, v, 0); v = vec_sld(v, x, 4); v = vec_sld(v, v, 12); } void y(V x) { v = vec_sld(v, v, 4); v = vec_sld(v, x, 4); v = vec_sld(v, v, 8); } }; template <int A, int B> inline void sl(V& v, V x) { v = vec_sld(v, v, A); v = vec_sld(v, x, 4); v = vec_sld(v, v, B); } 
extern "C" {
extern "C" void fn_0040ffe8(S* s, V v) { if (s->k == 0) { V z = {0, 0, 0, 0}; V* p = &v; *p = vec_sld(*p, *p, 0); *p = vec_sld(*p, z, 4); *p = vec_sld(*p, *p, 12); *p = vec_sld(*p, *p, 4); *p = vec_sld(*p, z, 4); *p = vec_sld(*p, *p, 8); } }
}
