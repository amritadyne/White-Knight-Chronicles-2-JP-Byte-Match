exec(open('/tmp/claude-0/h26.py').read())
MO='extern "C" { void fn_000e956c(u32, int); void fn_000e9538(u32); void fn_000e950c(u32, int); void fn_000e94b0(u32); u32 fn_000e6c3c(u32); int fn_00bc4a20(const char*, u64, ...); }\n'
ME='void lk() { fn_000e956c((u32)this, 0); } void ul() { fn_000e9538((u32)this); } void wt() { fn_000e950c((u32)this, 0); } void sg() { fn_000e94b0((u32)this); } bool run() { return (fn_000e6c3c(f) & 1) && e == -5; }'
MO=MO.replace('extern "C" { ','extern "C" { int fn_000e95d4(u32); int fn_000e95a0(u32); int fn_000ea480(u32, u32, u32, int); int fn_000ea180(u32, int, u32); int fn_000ea390(u32, u32, int); void fn_000ea240(u32, u32, int); extern const char g_011b31d8[], g_011b3290[], g_011c3ec8[], g_011c3e98[], g_011c4028[], g_011c3ff8[]; ',1).replace('fn_00bc4a20(const char*, u64, ...)','fn_00bc4a20(const char*, u64, ...)')
ER='#define UL(x) __builtin_expect(!!(x), 0)\n#define PR(o, r, l) fn_00bc4a20(g_011c3e98, (u64)g_011b31d8 + o, (u32)(r), g_011c3ec8, l)\n#define PS(o, r, l) fn_00bc4a20(g_011c3ff8, (u64)g_011b3290 + o, (u32)(r), g_011c4028, l)\n'
def SV(a,t='void* a'): return 'extern "C" NI void stub_%s(%s) { __asm__("":::"memory"); }\n'%(a,t)
