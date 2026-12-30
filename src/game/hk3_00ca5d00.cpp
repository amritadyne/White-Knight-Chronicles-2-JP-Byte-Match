// Accepts a waiting connection, reports it and wraps it in a new socket object.
#include "wkc2.h"
struct Memory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread Memory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
typedef long long s64_;
struct FdSet { int b[32]; }; struct Tv { s64_ sec; s64_ usec; };
struct Adr { u8 len; u8 family; u16 port; u32 addr; u8 zero[8]; }; struct Gen { u8 len; u8 family; char d[14]; };
#define SET(s, f) ((f)->b[(s) >> 5] |= 1 << ((s) & 31))
#define ISSET(s, f) ((f)->b[(s) >> 5] & (int)(1u << ((s) & 31)))
static inline void zr(FdSet* p) { for (u32 i = 0; i < 32; i++) p->b[i] = 0; }
struct Ref { u16 sz; short rc; };
struct CharArray { char* d; int n; int c; CharArray(int k) : d((char*)TM->allocateChunk(k, 24)), n(k), c(k) {} ~CharArray() { if (c >= 0) TM->deallocateChunk(d, c & 0x3fffffff, 24); } };
struct String { CharArray a; String() : a(1) { a.d[0] = 0; } void print(const char* f, ...) __asm__("fn_00c889d8"); };
struct RO { u16 sz; u16 rc; RO() : rc(1) {} virtual ~RO(); void* operator new(u32 n) { RO* p = (RO*)TM->allocateChunk(n, 22); p->sz = n; return p; } };
struct Os : RO { void* w; Os(char* b, int n) __asm__("fn_00c9ace8"); virtual ~Os() __asm__("fn_00ca29f0"); Os& operator<<(const String& s) __asm__("fn_00ca20f8"); };
struct Es : Os { Es(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); };
struct Err : RO { virtual void v1(); virtual void v2(); virtual int message(int a, int id, const char* b, const char* f, int l); }; extern Err* g_err_01558b94;
extern "C" { int fn_01058428(int, FdSet*, FdSet*, FdSet*, Tv*); int fn_010585c8(int, Gen*, u32*); int fn_010584e8(int, int, int, const char*, u32); }
struct Base { u16 m4; u16 m6; int q[6]; Base() __asm__("fn_00ca4f24"); virtual ~Base(); };
struct Sock : Base { int s; Sock(int a) : s(a) {} virtual ~Sock(); void* operator new(u32 n) { RO* p = (RO*)TM->allocateChunk(n, 22); p->sz = n; return p; } Sock* poll() __asm__("xg"); };
Sock* Sock::poll() { if (s != -1) { FdSet r; FdSet e; zr(&r); SET(s, &r); zr(&e); SET(s, &e); Tv t; t.sec = 0; t.usec = 0; if (fn_01058428(s + 1, &r, 0, &e, &t) > 0) { if (ISSET(s, &r)) { Adr a; u32 l = 16; const int k = fn_010585c8(s, (Gen*)&a, &l); String m; m.print("Socket got connection from [%lx:%d]\n", a.addr, a.port); { char buf[512]; Es o(buf, 512); o << m; g_err_01558b94->message(0, -1, buf, "System/Io/Socket/Ps3/hkPs3Socket.cpp", 306); } if (k != -1) { int one = 1; fn_010584e8(k, 6, 1, (const char*)&one, 4); return new Sock(k); } } } } return 0; }
// as .xg 00ca5d00
