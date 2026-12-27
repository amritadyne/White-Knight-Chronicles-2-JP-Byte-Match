from rj import *
go('00adea14','''typedef void (*Pf)(const char*, u32);
struct SG { u32 z[2]; void* al; u16 mx; u32 cp; Pf pr; }; extern @{x}SG sg __asm__("lbl_0141c5d8"); extern u32 so[] __asm__("lbl_014350e8");
extern "C" void fn_00bcddc0(void*, const char*, u32);''','''void f(@{s} s, u32 n) { @{b} }''',dict(x=[''],s=['const char*','char*','void*'],b=['if (sg.pr) sg.pr((const char*)s, n); else fn_00bcddc0(so, (const char*)s, n);','if (sg.pr != 0) { sg.pr((const char*)s, n); return; } fn_00bcddc0(so, (const char*)s, n);','Pf p = sg.pr; if (p) p((const char*)s, n); else fn_00bcddc0(so, (const char*)s, n);','if (!sg.pr) fn_00bcddc0(so, (const char*)s, n); else sg.pr((const char*)s, n);']),12)
