import io,contextlib
src=open('/tmp/claude-0/s/551377546439/scratchpad/u2/ot1.py').read().replace("gos('00ba0d44',E,600)",'').replace("r=gos('00b9c544'","r=(lambda *a:0)('00b9c544'")
exec(src)
A0='if (mparams.gm == 0) mparams.gm = (mstate)m; { int r = sys_lwmutex_create(&mparams.gm->mutex, g_011bf108_); if (r) ABORT;'
assert A0 in F
b=B[2]
SC=re.sub(r'static inline int sc2.*\n.*\n',lambda m:'static inline int sc2(int n, u64 a1, u64 a2, u64 a3, u64 a4) { register u64 p1 __asm__("3") = a1; register u64 p2 __asm__("4") = a2; register u64 p3 __asm__("5") = a3; register u64 p4 __asm__("6") = a4; register u64 p5 __asm__("7"); register u64 p6 __asm__("8"); register u64 p7 __asm__("9"); register u64 p8 __asm__("10"); register u64 p11 __asm__("11") = n; __asm__ volatile ("sc" : "=r"(p11), "=r"(p1), "=r"(p2), "=r"(p3), "=r"(p4), "=r"(p5), "=r"(p6), "=r"(p7), "=r"(p8) : "r"(p11), "r"(p1), "r"(p2), "r"(p3), "r"(p4) : "r0", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }\nstatic inline int sc1(int n, u64 a1) { register u64 p1 __asm__("3") = a1; register u64 p2 __asm__("4"); register u64 p3 __asm__("5"); register u64 p4 __asm__("6"); register u64 p5 __asm__("7"); register u64 p6 __asm__("8"); register u64 p7 __asm__("9"); register u64 p8 __asm__("10"); register u64 p11 __asm__("11") = n; __asm__ volatile ("sc" : "=r"(p11), "=r"(p1), "=r"(p2), "=r"(p3), "=r"(p4), "=r"(p5), "=r"(p6), "=r"(p7), "=r"(p8) : "r"(p11), "r"(p1) : "r0", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }\n',SC,1)
AL=[A0,'{ int r; if (mparams.gm == 0) mparams.gm = (mstate)m; r = sys_lwmutex_create(&mparams.gm->mutex, g_011bf108_); if (r) ABORT;',
'{ struct malloc_params* p = &mparams; int r; if (p->gm == 0) p->gm = (mstate)m; r = sys_lwmutex_create(&p->gm->mutex, g_011bf108_); if (r) ABORT;',
'{ mstate g = mparams.gm; int r; if (g == 0) mparams.gm = g = (mstate)m; r = sys_lwmutex_create(&g->mutex, g_011bf108_); if (r) ABORT;',
'{ int r; if (mparams.gm != 0) m = mparams.gm; else mparams.gm = (mstate)m; r = sys_lwmutex_create(&((mstate)m)->mutex, g_011bf108_); if (r) ABORT;',
'{ int r; mstate g; if ((g = mparams.gm) == 0) { g = (mstate)m; mparams.gm = g; } r = sys_lwmutex_create(&g->mutex, g_011bf108_); if (r != 0) ABORT;']
r=gos('00ba0d44',[H+SC+F.replace('@B',b).replace(A0,x) for x in AL]+[(H+SC+F.replace('@B',b).replace(A0,x)).replace('mstate volatile gm','mstate gm') for x in AL],700)

if r[0][1]==0: open(S+'/dl_ffi/dl_44.c','w').write(SC+F.replace('@B',b).replace(A0,AL[r[0][2]]))
