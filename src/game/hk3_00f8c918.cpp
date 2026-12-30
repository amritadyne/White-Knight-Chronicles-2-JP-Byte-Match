#include "wkc2.h"
struct RO { virtual ~RO(); u16 ms, rc; };
struct Os { void* vt; u32 a, b; };
extern "C" { void stub_010573d4(void*, char*, int); void stub_01057404(void*); }
struct OB { virtual ~OB() {} };
struct OA : RO { void* b; OA(char* p, int n) __asm__("fn_010573d4"); };
struct Osb { virtual ~Osb() __asm__("fn_01057404"); u32 a, b; };
struct Oss : Osb { Oss(char* p, int n) __asm__("fn_010573d4"); virtual ~Oss() {} Oss& operator<<(const char*) __asm__("fn_010573e4"); Oss& operator<<(u32) __asm__("fn_01057414"); Oss& operator<<(float) __asm__("fn_01057424"); };
struct Er { virtual ~Er(); virtual void v2(); virtual void v3(); virtual int ms(int t, int id, const char* b, const char* f, int l); virtual void v5(); virtual void v6(); virtual void v7(); virtual void sb(int id, const char* n); virtual void se(); };
extern Er* g_01558b94;
struct TA { u32 p[12]; u32 q; float f; void rp() const __asm__("xg"); };
#define R(L, E) { char b[512]; Oss o(b, 512); o << E; g_01558b94->ms(0, -1, b, "Animation/Util/hkaTrackAnalysis.cpp", L); }
void TA::rp() const { g_01558b94->sb(0x432434A4, "Track Analysis");
R(47, "Total DOFs " << p[11] + q)
R(48, "Static position DOFs " << p[0])
R(49, "Static rotation DOFs " << p[1])
R(50, "Static scale DOFs " << p[2])
R(51, "Static float DOFs " << p[3])
R(52, "Clear position DOFs " << p[4])
R(53, "Clear rotation DOFs " << p[5])
R(54, "Clear scale DOFs " << p[6])
R(55, "Dynamic position DOFs " << p[7])
R(56, "Dynamic rotation DOFs " << p[8])
R(57, "Dynamic scale DOFs " << p[9])
R(58, "Dynamic float DOFs " << p[10])
R(59, "Redundancy " << f)
g_01558b94->se(); }
// as .xg 00f8c918
