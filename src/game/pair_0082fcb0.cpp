#include "wkc2.h"
struct S; struct X; struct U; struct V; struct K264; struct EE { char p[264]; K264* k264; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p[108]; E8* k108; }; extern W1* g_014a54b8;
extern "C" void fn_00bc80a0(void*, int, u32);
extern "C" void fn_00bc87a0(char*, const char*);
extern "C" u8 fn_00bc8880(K264*, const char*);
struct D { union { u64 q0; char p[40]; }; u32 k40; char q[20]; u32 k64, k68, k72; char r[36]; u16 h112, h114; char t[4]; u8 b120, b121, b122; char u[17]; const char** k140; char w[4]; u8 b148, b149; };
struct A { char p0[136]; char s136[140]; u32 k276; char p1[20]; u32 k300, k304, k308; char p2[464]; char s776[512]; u16 h1288, h1290; char p3[132]; u8 b1424, b1425, b1426; char p4[137]; char s1564[260]; char s1824[520]; char s2344[4]; }; struct B { char p[312]; char* k[4]; };
extern "C" static u8 __attribute__((noinline)) stub_0082eec0(S* p0, X* p1, D* p2, B* p3, U* p4, U* p5, U* p6) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5), "r"(p6)); return r; }

extern "C" int fn_0082fcb0(S* s, X* x, A* a, B* b, U* u, U* v, U* w) { if (!a || !b) return 0; const char* nm; D d; fn_00bc80a0(&d, 0, 152); fn_00bc87a0(b->k[0], a->s136); fn_00bc87a0(b->k[1], a->s776); fn_00bc87a0(b->k[2], a->s1564); fn_00bc87a0(b->k[3], a->s1824); d.b120 = a->b1424; d.b121 = a->b1425; d.b122 = a->b1426; d.h114 = a->h1290; d.h112 = a->h1288; d.k72 = a->k308; d.k40 = a->k276; d.k64 = a->k300; d.k68 = a->k304; K264* k = g_014a54b8->k108->k8->k264; if (k) { d.b149 = fn_00bc8880(k, "QuestTransformNum"); d.b148 = fn_00bc8880(k, "QuestJoinNum"); } nm = a->s2344; d.k140 = &nm; return stub_0082eec0(s, x, &d, b, u, v, w); }
