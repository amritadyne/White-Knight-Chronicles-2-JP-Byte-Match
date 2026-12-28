#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { bool z; };   
 
extern "C" {


extern "C" void* fn_00076c34(S* s, void* a1, int a2) { u32 v1; char* v2; int v5; int v8; if (a1 != 0) {  if (((char*)((char*)a1 + a2) + -1) >= a1) { v1 = (int)(-1); v2 = (char*)(a1); do { v1 = (int)((v1 >> 8) ^ (FIELD(u32, (((v1 ^ FIELD(u8, v2, 0)) << 2) & 0x3fc) + s, 0))); v2 = (char*)((char*)v2 + 1); } while (((char*)((u32)a1 + a2) + -1) >= v2); v5 = (int)(~(v1 | v1)); } else { v5 = (int)(0); } v8 = (int)(v5);  return (void*)(v8); } else {  v8 = (int)(0);  return (void*)(v8); } }
}
