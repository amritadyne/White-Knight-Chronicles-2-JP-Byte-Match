from pad import *
z=open(S+'/dl_ffi/dl.c').read(); i,j=cut(z,'00b9d02c'); H=z[:i]
L=[l for l in z[:j+4000].split('\n') if 'sys_lwmutex_unlock' in l or 'sys_lwmutex_create' in l]; print([l[:300] for l in L][:2])
V=[]
O='extern u32 g_015526b8_[]; int sys_lwmutex_lock(void*, u64); int sys_lwmutex_unlock(void*);\nvoid fn_00b9c544(int* once, void (*fn)(void)) { %s }\n'
W=['if (*once == 0) { if (sys_lwmutex_lock(g_015526b8_, 0)) ABORT; if (*once == 0) { fn(); *once = 2; } if (sys_lwmutex_unlock(g_015526b8_)) ABORT; }',
'if (*once != 0) return; if (sys_lwmutex_lock(g_015526b8_, 0)) ABORT; if (*once == 0) { fn(); *once = 2; } if (sys_lwmutex_unlock(g_015526b8_)) ABORT;']
W+=['struct lk* l; if (*once != 0) return; l = &g_015526b8_; if (sys_lwmutex_lock(l, 0)) ABORT; if (*once == 0) { fn(); *once = 2; } if (sys_lwmutex_unlock(l)) ABORT;',
'if (*once == 0) { int r = sys_lwmutex_lock(&g_015526b8_, 0); if (r != 0) ABORT; if (*once == 0) { fn(); *once = 2; } r = sys_lwmutex_unlock(&g_015526b8_); if (r != 0) ABORT; }']
W+=[w.replace('sys_lwmutex_lock(g_015526b8_, 0)','lk0(g_015526b8_)').replace('sys_lwmutex_unlock(g_015526b8_)','ul0(g_015526b8_)') for w in W[:2]]
W=[w.replace('(g_0155','(&g_0155') for w in W]
O=O.replace('extern u32 g_015526b8_[];','struct lk { u32 a[6]; }; extern struct lk g_015526b8_;').replace('\nvoid','\nstatic int lk0(void* p) { return sys_lwmutex_lock(p, 0); } static int ul0(void* p) { return sys_lwmutex_unlock(p); }\nvoid')

o2='struct lk { u32 a[6]; }; extern struct lk g_015526b8_; int sys_lwmutex_lock(void*, u64); int sys_lwmutex_unlock(void*);\n'
Q=['void fn_00b9c544(int* once, void (*fn)(void)) { if (*once == 0) { void* l = &g_015526b8_; if (sys_lwmutex_lock(l, 0)) ABORT; if (*once == 0) { fn(); *once = 2; } if (sys_lwmutex_unlock(l)) ABORT; } }',
'static void lkk(void* l) { if (sys_lwmutex_lock(l, 0)) ABORT; }\nstatic void ukk(void* l) { if (sys_lwmutex_unlock(l)) ABORT; }\nvoid fn_00b9c544(int* once, void (*fn)(void)) { if (*once == 0) { lkk(&g_015526b8_); if (*once == 0) { fn(); *once = 2; } ukk(&g_015526b8_); } }',
'void fn_00b9c544(int* once, void (*fn)(void)) { while (*once == 0) { if (sys_lwmutex_lock(&g_015526b8_, 0)) ABORT; if (*once == 0) { fn(); *once = 2; } if (sys_lwmutex_unlock(&g_015526b8_)) ABORT; break; } }',
'void fn_00b9c544(int* once, void (*fn)(void)) { switch (*once) { case 0: if (sys_lwmutex_lock(&g_015526b8_, 0)) ABORT; if (*once == 0) { fn(); *once = 2; } if (sys_lwmutex_unlock(&g_015526b8_)) ABORT; } }',
'void fn_00b9c544(int* once, void* f) { void (*fn)(void) = (void (*)(void))f; if (*once == 0) { if (sys_lwmutex_lock(&g_015526b8_, 0)) ABORT; if (*once == 0) { fn(); *once = 2; } if (sys_lwmutex_unlock(&g_015526b8_)) ABORT; } }',
'struct on { int s; };\nvoid fn_00b9c544(struct on* once, void (*fn)(void)) { if (once->s == 0) { if (sys_lwmutex_lock(&g_015526b8_, 0)) ABORT; if (once->s == 0) { fn(); once->s = 2; } if (sys_lwmutex_unlock(&g_015526b8_)) ABORT; } }',
'void fn_00b9c544(int* once, void (*fn)(void)) { if (*once != 0) return; if (sys_lwmutex_lock(&g_015526b8_, 0) != 0) ABORT; else { if (*once == 0) { fn(); *once = 2; } if (sys_lwmutex_unlock(&g_015526b8_) != 0) ABORT; } }']
r=gos('00b9c544',[o2+'typedef unsigned int u32x;\n'.replace('u32x;','u32y;')+q+'\n' if 0 else H+o2+q+'\n' for q in Q]+[H+o2+q.replace(' ABORT','; else ABORT').replace('if (sys_lwmutex_lock(&g_015526b8_, 0));','if (!sys_lwmutex_lock(&g_015526b8_, 0));').replace('if (sys_lwmutex_unlock(&g_015526b8_));','if (!sys_lwmutex_unlock(&g_015526b8_));')+'\n' for q in Q[2:3]],500)
SC='''static inline int sc2(int n, u64 a, u64 b, u64 c, u64 d) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r5 __asm__("5") = c; register u64 r6 __asm__("6") = d; register u64 r11 __asm__("11") = n; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r5), "+r"(r6), "+r"(r11) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
static inline int sc1(int n, u64 a) { register u64 r3 __asm__("3") = a; register u64 r11 __asm__("11") = n; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
extern u32 g_0141e320_[2]; extern u32 g_011bf428_; extern const char g_msg_[57] __attribute__((aligned(8)));
struct meminfo { u32 total, avail; };
'''
F='void fn_00ba0d44(void* m) { if (mparams.gm == 0) mparams.gm = (mstate)m; { int r = sys_lwmutex_create(&mparams.gm->mutex, g_011bf108_); if (r) ABORT; g_0141e320_[0] = g_0141e320_[1]; { struct meminfo mi; u32 lim; sc1(352, (u32)&mi); lim = g_011bf428_; if ((mi.avail >> 20) < lim) { @B unsigned n; sc2(403, 1, (u32)buf, 57, (u32)&n); mparams.limit = r; } else mparams.limit = lim << 20; } } }\n'
B=['char buf[57] __attribute__((aligned(16))); memcpy(buf, g_msg_, 57);','char buf[57]; memcpy(buf, g_msg_, 57);','char buf[] = "%s";'%('x'*56)]
E=[H+SC+F.replace('@B',b) for b in B]+[H+SC+F.replace('@B',b).replace('mparams.limit = r;','mparams.limit = 0;') for b in B]
gos('00ba0d44',E,600)
