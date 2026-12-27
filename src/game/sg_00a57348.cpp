#include "wkc2.h"
struct Bl_00a57348 { char z[160]; }; struct Ob_00a57348 { int m_0; int m_4; char m_8[16]; int m_24, m_28; char m_32; char y[15]; int m_48; int m_52; int m_56[16]; char m_120[17]; char m_137; char y2[18]; char m_156[116]; int m_272, m_276, m_280; char y3[12]; }; struct Tb_00a57348 { char z[228]; char m_228[116]; char w[32]; };
extern "C" { void* memset(void*, int, unsigned int); void* memcpy(void*, const void*, unsigned int); unsigned int strlen(const char*); char* strncpy(char*, const char*, unsigned int); }
extern "C" void fn_00a33aa8(Tb_00a57348*);
void f_00a57348(Ob_00a57348* o, const char* a, const char* b, int c, int d) { Tb_00a57348 t; memset(o, 0, 296); fn_00a33aa8(&t); memcpy(o->m_156, t.m_228, 116); o->m_0 = 1; o->m_52 = d; if (a) strncpy(o->m_120, a, strlen(a) + 1); else o->m_120[0] = 0; o->m_272 = 256; __builtin_memset(o->m_56, 0, 64); o->m_4 = 1; o->m_137 = 0; strncpy(o->m_8, b, strlen(b) + 1); o->m_32 = 0; o->m_24 = c; o->m_28 = 0; o->m_48 = 0; o->m_276 = 0; o->m_280 = 0; }
// as ._Z10f_00a57348P11Ob_00a57348PKcS2_ii 00a57348
