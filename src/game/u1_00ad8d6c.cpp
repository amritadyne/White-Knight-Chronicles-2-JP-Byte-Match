extern "C" void stub_any();
#include "wkc2.h"
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
extern double tk __asm__("lbl_015502a8");
extern "C" void fn_00adea8c(const char*, ...);
struct Nm_00ad8d6c { const char* s; u32 h; const char* g() const { return *s ? s : "N/A"; } };
struct Op_00ad8d6c { u32 z[13]; Nm_00ad8d6c nm; int t; int ty; volatile int er; };
static inline const char* es(int e) { switch (e) { case 0: return "CELL_FIOS_NOERROR"; case (int)0x80010701: return "CELL_FIOS_ERROR_INPROGRESS"; case (int)0x80010702: return "CELL_FIOS_ERROR_UNKNOWNCALLBACKEVENT"; case (int)0x80010703: return "CELL_FIOS_ERROR_NOTREADY"; case (int)0x80010704: return "CELL_FIOS_ERROR_TIMEOUT"; case (int)0x80010705: return "CELL_FIOS_ERROR_BADPATH"; case (int)0x80010706: return "CELL_FIOS_ERROR_BADHANDLE"; case (int)0x80010707: return "CELL_FIOS_ERROR_BADPARAM"; case (int)0x80010708: return "CELL_FIOS_ERROR_CANCELLED"; case (int)0x80010709: return "CELL_FIOS_ERROR_EOF"; case (int)0x8001070a: return "CELL_FIOS_ERROR_NOMEM"; case (int)0x8001070b: return "CELL_FIOS_ERROR_BADOFFSET"; case (int)0x8001070c: return "CELL_FIOS_ERROR_BADCALLBACK"; case (int)0x8001070d: return "CELL_FIOS_ERROR_PLATFORM"; case (int)0x8001070e: return "CELL_FIOS_ERROR_ACCESS"; case (int)0x8001070f: return "CELL_FIOS_ERROR_DECOMPRESSION"; case (int)0x80010710: return "CELL_FIOS_ERROR_READONLY"; case (int)0x80010711: return "CELL_FIOS_ERROR_NOBLOCK"; case (int)0x80010712: return "CELL_FIOS_ERROR_NOPATH"; case (int)0x80010713: return "CELL_FIOS_ERROR_MEDIAGONE"; case (int)0x80010714: return "CELL_FIOS_ERROR_CANTIMMED"; default: return "UNKNOWN ERROR"; } }
static inline s64 t2ms(s64 t) { return ((s64)(u64)((double)t / tk) + 999) / 1000; }
static inline const char* nu(u32 s) { return *(const char*)s ? (const char*)s : "N/A"; }
static inline const char* nk(Nm_00ad8d6c k) { return k.g(); }
static inline const char* nr(const Nm_00ad8d6c* n) { u32 s = (u32)n->s; if (*(const char*)s == 0) s = (u32)"N/A"; return (const char*)s; }
void f_00ad8d6c(Op_00ad8d6c* o) { s64 n = tb(); double r = tk; int e = o->er; int q = o->t; const char* s = es(o->er); const char* p = nk(o->nm); fn_00adea8c("%09.4f: %14s op $%08X, err = $%08X / %-26s       %s\n", (float)(((s64)(u64)((double)n / r) + 999) / 1000) / 1000000.0f, "completed", q, e, s, p); }
// as ._Z10f_00ad8d6cP11Op_00ad8d6c 00ad8d6c
