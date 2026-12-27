#include "wkc2.h"
#include "wkc2_vmath.h"
struct P3 { int a, b, c; }; extern "C" { P3 fn_00bc8a30(int); void fn_01056904(P3, void*, u32); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct Cb { char n[31]; u8 z; Cb() {} virtual ~Cb() {} virtual void k(); };
struct D_0084d7a4 : Cb { char p[292]; void* k328; int k332; u32 k336; virtual ~D_0084d7a4(); virtual void k(); };
D_0084d7a4::~D_0084d7a4() { if (k328 && k336) { P3 h = fn_00bc8a30(16); u32 s = k336 * 60; fn_01056904(h, k328, s & ~3); k328 = 0; k336 = 0; } }
