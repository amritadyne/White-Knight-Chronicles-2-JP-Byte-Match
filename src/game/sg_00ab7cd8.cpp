#include "wkc2.h"
struct Pt_00ab7cd8 { u32 m_0; char s[1]; const char* c() const { return s[0] ? s : 0; } }; struct Fs_00ab7cd8 { char z[284]; void* m_284; Pt_00ab7cd8 p; };
extern "C" { u32 fn_00bc8710(const char*); int fn_00bcdc20(char*, u32, const char*, ...); void* fn_00ad2c94(void*, const void*, const char*, u32, void**); int fn_00aca6b4(void*, long long); int fn_00adea8c(const char*, ...); }
void* f_00ab7cd8(Fs_00ab7cd8* p, const char* s) { u32 n = fn_00bc8710(p->p.c()) + 2 + fn_00bc8710(s); char* b = (char*)__builtin_alloca(n); fn_00bcdc20(b, n, "%s/%s", p->p.c(), s); void* h = 0; int e = fn_00aca6b4(fn_00ad2c94(p->m_284, 0, b, 11, &h), 0); if (__builtin_expect(e != 0, 0)) { fn_00adea8c("FIOS openCacheFile('%s') failed, err = %d\n", b, e); return 0; } return h; }
// as ._Z10f_00ab7cd8P11Fs_00ab7cd8PKc 00ab7cd8
