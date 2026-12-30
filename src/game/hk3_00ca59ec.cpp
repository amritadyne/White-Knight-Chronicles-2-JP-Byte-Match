// Opens a listening socket on a port.
#include "wkc2.h"
enum HR { OK, FL }; struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct Adr { u8 len; u8 family; u16 port; u32 addr; u8 zero[8]; }; struct Gen { u8 len; u8 family; char d[14]; };
extern "C" { int fn_01058528(int, int, int); int fn_010584e8(int, int, int, const void*, u32); int fn_01058588(int, const Gen*, u32); int fn_01058408(int, int); void fn_0105aa28(); }
struct Base { virtual ~Base(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void close(); }; static inline void cl(Base* p) { p->close(); }
struct Sock : Base { int pad[7]; int s; void cls() { close(); } HR create() { ((Base*)this)->close(); const int r = fn_01058528(2, 1, 0); s = r; return r == -1 ? FL : OK; } HR listen(u16 port) __asm__("xg"); };
HR Sock::listen(u16 port) { if (create()) return FL; Adr a; a.family = 2; a.addr = 0; a.port = port; int one = 1; fn_010584e8(s, 0xffff, 4, &one, 4); const Gen* const p = (const Gen*)&a; if (fn_01058588(s, p, 16) == -1) { ((Base*)this)->close(); return FL; } if (fn_01058408(s, 2) == -1) { ((Base*)this)->close(); } else { fn_0105aa28(); return OK; } return FL; }
// as .xg 00ca59ec
