import sys
from rj import *
m=sys.argv[1]; SECS=float(sys.argv[2])
if m=='a': go('00ae4078','''struct Nd { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual u32 id(); virtual bool grp(); virtual void v8(); virtual u32 kids(); virtual u32 size(); virtual void v11(); virtual void v12(); virtual const char* n1(); virtual const char* n2(); virtual u32 rd(@{bt}*, @{sz}); };
extern "C" { int fn_00bcdc80(const char*); int fn_00bcc1d0(const char*, ...); static __attribute__((noinline)) void fn_00ae4024(int n) { __asm__ volatile("" : : "r"(n) : "memory"); stub_any(); } }
''','''void f(Nd* n, @{it} d) { fn_00ae4024(d); fn_00bcdc80("--------------------"); fn_00ae4024(d); if (n->grp()) fn_00bcc1d0("group "); else fn_00bcc1d0("block "); fn_00bcc1d0("id = %d\\n", n->id());
@{K} u32 k = n->size(); if (k != 0) { fn_00ae4024(d); fn_00bcc1d0("data size = %d\\n", k); }
const char* s = n->n1(); if (s) { fn_00ae4024(d); fn_00bcc1d0("id name = %s\\n", s); } @{S2} if (s) { fn_00ae4024(d); fn_00bcc1d0("block name = %s\\n", s); }
if (k != 0) { @{bt} b[@{bn}]; u32 m = n->rd(b, 8); fn_00ae4024(d); fn_00bcc1d0("data = "); for (@{lt} i = 0; i < m; i++) fn_00bcc1d0("%02x:", b[i]); fn_00bcdc80("...."); } }'''.replace('if (s) { fn_00ae4024(d); fn_00bcc1d0("block','if (@{s2}) { fn_00ae4024(d); fn_00bcc1d0("block').replace('"block name = %s\\n", s','"block name = %s\\n", @{s2}'),dict(bt=['u8'],sz=['int','u32'],it=['u32'],K=['if (n->kids() != 0) { fn_00ae4024(d); fn_00bcc1d0("child num = %d\\n", n->kids()); }','int c = n->kids(); if (c != 0) { fn_00ae4024(d); fn_00bcc1d0("child num = %d\\n", c); }','if (int c = n->kids()) { fn_00ae4024(d); fn_00bcc1d0("child num = %d\\n", c); }'],S2=['const char* s2 = n->n2();'],s2=['s2'],bn=['8','16'],lt=['int','u32']),SECS)
if m=='b': go('00ae6978','''extern "C" { void* fn_00bc96b0(void*, const void*, u32); void fn_00bcde40(const void*); bool fn_00bcde30(void*, u32, bool); } typedef u32 sz_; struct Sv { @{al} al; }; struct St : Sv { union { char bf[16]; char* pt; }; sz_ n; sz_ rs;
 char* mp() { return 16 <= rs ? pt : bf; } const char* mp() const { return 16 <= rs ? pt : bf; } void eos(sz_ k) { @{EO} } bool ins(const char* p) { if (p < mp() || mp() + n <= p) return false; return true; } void xran() const; bool grow(sz_ k, bool t = false);
 St& erase(sz_ o, sz_ c = (sz_)-1) { if (n < o) xr(); if (n - o < c) c = n - o; if (0 < c) { fn_00bc96b0(mp() + o, mp() + o + c, n - o - c); sz_ k = n - c; eos(k); } return *this; }
 void xr() const { fn_00bcde40(this); }
 St& asg(const St& r, sz_ o, sz_ c) { if (r.n < o) xr(); sz_ k = r.n - o; if (c < k) k = c; if (this == &r) { erase((sz_)(o + k)); erase(0, o); } else if (gr(k)) { cpy(mp(), r.mp() + o, k); eos(k); } return *this; }
 bool gr(sz_ k) { return fn_00bcde30(this, k, false); } static void cpy(char* a, const char* b, sz_ k) { __builtin_memcpy(a, b, k); }
 St& asg(const char* p, sz_ k) { if (ins(p)) return asg(*this, p - mp(), k); if (gr(k)) { cpy(mp(), p, k); eos(k); } return *this; } St& asg(const char* p) { return asg(p, __builtin_strlen(p)); } };
extern "C" int fn_01057a08(int); @{G}
''','''void f() { @{gs}.asg("/app_home/"); fn_01057a08(23); fn_01057a08(14); }''',dict(al=['u32','void*'],EO=['mp()[n = k] = 0;','n = k; mp()[k] = 0;','char z = 0; mp()[n = k] = z;'],
 G=['struct GG { u32 z; St s; }; extern GG gg __asm__("lbl_015502c8");','struct GG { u32 z; St s; }; GG gg;'],gs=['gg.s']),SECS)
