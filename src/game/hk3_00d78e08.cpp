#include "wkc2.h"
struct TM_ { void* ac(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" { void fn_00c86700(void* a, int n, int s); void* fn_00c86d2c(void* d, const void* s, int n); int fn_00c86adc(const char* s); const char* fn_00d80b38(int t); int fn_00c87090(char* b, int n, const char* f, ...); }
template<class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, cp() * sizeof(T), 24); } int cp() const { return c & 0x3fffffff; }
 void rs(int k) { if (cp() < k) { const int z = cp() * 2; fn_00c86700(this, k < z ? z : k, sizeof(T)); } } void ss(int k) { rs(k); n = k; } T* be() { return d; } };
struct String { Ar<char> a; String(const char* s) { const int k = fn_00c86adc(s) + 1; a.ss(k); fn_00c86d2c(a.be(), s, k); } String(const String&) __asm__("fn_00c87898"); String operator+(const char* s) const __asm__("fn_00c87c1c"); };
struct Osb { virtual ~Osb() __asm__("fn_00ca29f0"); u32 a, b; };
struct Oss : Osb { Oss(char* p, int n) __asm__("fn_00c9ace8"); virtual ~Oss() {} Oss& operator<<(const char*) __asm__("fn_00ca2abc"); Oss& operator<<(const String&) __asm__("fn_00ca20f8"); };
struct Er { virtual ~Er(); virtual void v2(); virtual void v3(); virtual int ms(int t, int id, const char* b, const char* f, int l); virtual void v5(); virtual void v6(); virtual void v7(); virtual void sb(int id, const char* n); virtual void se(); };
extern Er* g_01558b94;
enum Ty { T0, T1 = -1 };
struct Te { s8 a, b, pr; };
struct Tb { Te e[32][32]; };
struct Dp { u8 z[7600]; Tb* d; Tb* c; void go() __asm__("xg"); };
void Dp::go() {
 g_01558b94->sb(0x5e4345e4, "hkpCollisionDispatcher::debugPrintTable");
 if (d && c) {
  { Ty i = T0; Ty k = T0; do { {  char q[256]; String s = String("\nEntries for (continuous)") + fn_00d80b38(k); { char b[512]; Oss os(b, 512); os << s; g_01558b94->ms(0, -1, b, "Dispatch/hkpCollisionDispatcher.cpp", 546); } for (int j = 1; j < 32; j++) { Te& e = c->e[i][j]; if (e.pr <= 99) { const char* n1 = fn_00d80b38(j); const char* n2 = fn_00d80b38(e.a); const char* n3 = fn_00d80b38(e.b); fn_00c87090(q, 255, "vs %30s <%i:%s-%s>", n1, e.pr, n2, n3); { char b[512]; Oss os(b, 512); os << q; g_01558b94->ms(0, -1, b, "Dispatch/hkpCollisionDispatcher.cpp", 561); } } } } i = (Ty)(i + 1); k = i; } while (i < 32); }
  for (int i = 0; i < 32; i++) { String s = String("\nEntries for (discrete)") + fn_00d80b38(i); { char b[512]; Oss os(b, 512); os << s; g_01558b94->ms(0, -1, b, "Dispatch/hkpCollisionDispatcher.cpp", 569); } for (int j = 1; j < 32; j++) { char q[256]; Te& e = d->e[i][j]; if (e.pr <= 99) { const char* n1 = fn_00d80b38(j); const char* n2 = fn_00d80b38(e.a); const char* n3 = fn_00d80b38(e.b); fn_00c87090(q, 255, "vs %30s <%i:%s-%s>", n1, e.pr, n2, n3); { char b[512]; Oss os(b, 512); os << q; g_01558b94->ms(0, -1, b, "Dispatch/hkpCollisionDispatcher.cpp", 584); } } } }
  g_01558b94->se(); } }
// as .xg 00d78e08

