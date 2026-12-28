#include "wkc2.h"
extern "C" struct S3 { short x, y, z; }; struct A { S3 v; char q[458]; }; struct B { char p[29840]; A a[4]; }; struct V4 { float x, y, z, w; }; extern "C" { void fn_00578128(B** s, int i, V4* o) { S3* p = (S3*)((char*)*s + i * 464 + 29840); o->x = (float)p->x / 10.0f; o->y = (float)p->y / 10.0f; o->z = (float)p->z / 10.0f; } } 
