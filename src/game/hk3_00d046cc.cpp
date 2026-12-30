#include "wkc2.h"
struct Mb { const char* n; const struct Cl* c; void* e; u8 ty; u8 sb; short k; u16 fl; const Cl* cp() const __asm__("fn_00c94ab8"); int cs() const __asm__("fn_00c94ac8"); };
struct Cl { int nd() const __asm__("fn_00c92ae0"); const Mb& md(int i) const __asm__("fn_00c92b10"); u32 hd(int i, void* r) const __asm__("fn_00c93cb0"); };
u32 xg(const Cl& c, const Mb& m, int i, void* g) __asm__("xg");
static inline u32 l3(const Cl& c, const Mb& m, int i, void* g) { u32 r = c.hd(i, g); if (m.ty == 25) { const Cl* const z = m.cp(); if (z) { int k = 1; if (m.cs()) k = m.cs(); for (int a = 0; a < k; a++) { for (int j = 0; j < z->nd(); j++) { const u32 v = xg(*z, z->md(j), j, g); r = v ? r : 0; } } } } return r; }
static inline u32 l2(const Cl& c, const Mb& m, int i, void* g) { u32 r = c.hd(i, g); if (m.ty == 25) { const Cl* const z = m.cp(); if (z) { int k = 1; if (m.cs()) k = m.cs(); for (int a = 0; a < k; a++) { for (int j = 0; j < z->nd(); j++) { const u32 v = l3(*z, z->md(j), j, g); r = v ? r : 0; } } } } return r; }
static inline u32 l1(const Cl& c, const Mb& m, int i, void* g) { u32 r = c.hd(i, g); if (m.ty == 25) { const Cl* const z = m.cp(); if (z) { int a; int k = 1; if (m.cs()) k = m.cs(); for (a = 0; a < k; a++) { for (int j = 0; j < z->nd(); j++) { const u32 v = l2(*z, z->md(j), j, g); r = v ? r : 0; } } } } return r; }
u32 xg(const Cl& c, const Mb& m, int i, void* g) { u32 r = c.hd(i, g); if (m.ty == 25) { const Cl* const z = m.cp(); if (z) { int k = 1; if (m.cs()) k = m.cs(); for (int a = 0; a < k; a++) { for (int j = 0; j < z->nd(); j++) { const u32 v = l1(*z, z->md(j), j, g); r = v ? r : 0; } } } } return r; }
// as .xg 00d046cc
