#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3(); virtual void vf4(); virtual void vf5(); virtual void vf6(); virtual void vf7(); virtual void vf8(); virtual void vf9(); virtual void vf10(); virtual void vf11(); virtual void vf12(); virtual void vf13(); virtual void vf14(); virtual void* vf15(void); char z4[192]; u32 a196; };
 
struct R314 { char b[314]; };
extern "C" {


struct Q314 { char p[238]; R314 a[250]; char q[78754-238-250*314]; R314 b[250]; };
extern "C" void* fn_007b3238(S* s) { short* t = (short*)s->vf15(); if (s->a196 == 0) return &((Q314*)s)->a[t[5]]; return &((Q314*)s)->b[t[5]]; }
}
