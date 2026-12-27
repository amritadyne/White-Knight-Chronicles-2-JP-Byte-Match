#include "wkc2.h"
struct L { u32 a; bool b; float x, y, z, w; }; struct GM { char z[21216]; char o[20932]; int k; }; struct GQ { char z[856012]; GM* m; }; struct GA { char z[128]; u32 p; }; extern GA* g_014a54b8; extern "C" int fn_000fde80(void*, int, int, int, void*, int, int); 
extern "C" u8 fn_001442d4(u32 a, bool b, float x, float y, float z, float w) { L l; l.a = a; l.b = b; void* p = (void*)g_014a54b8->p; l.x = x; l.y = y; l.z = z; l.w = w; return fn_000fde80(p, 0, 4115, 24, &l, 1, 0); }
