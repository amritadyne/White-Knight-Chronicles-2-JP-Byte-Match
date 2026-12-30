// Alignment of a class member: its type's, the largest of a struct's members, or what its flags ask for.
// The structure follows the public reconstruction in momusdigital/fnv_decomp (hkClassMember::getAlignment).
#include "wkc2.h"
struct Cls; struct Ty { int type; const char* name; short size; short align; }; extern const Ty g_01557528[];
struct Mb { const char* name; const Cls* cls; const void* en; u8 type; u8 sub; short n; u16 flags; int rq() const { return flags & 256 ? 16 : 8; } bool fl(int m) const { return (flags & m) != 0; } int ty() const { return type == 24 || type == 31 ? sub : type; } int al() const __asm__("xg"); };
struct Cls { int nm() const __asm__("fn_00c92ae0"); const Mb& mb(int i) const __asm__("fn_00c92b10"); };

#define MX(a, b) ((a) > (b) ? (a) : (b))
#define MY(a, b) ((a) < (b) ? (b) : (a))
inline int Mb::al() const { int t = type; if (t == 24 || t == 31) t = sub; int a; if (t == 25) { int m = 1; for (int i = 0; i < cls->nm(); i++) { if (cls->mb(i).al() > m) m = cls->mb(i).al(); } a = m; } else { a = g_01557528[t].align; } if (fl(384)) { int r = fl(256) ? 16 : 8; if (a < r) a = r; } return a; }
int (Mb::*use)() const = &Mb::al;
// as .xg 00c95d40
