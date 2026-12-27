import io,contextlib
src=open('/tmp/claude-0/s/551377546439/scratchpad/u2/ot1.py').read().replace("gos('00ba0d44',E,600)",'').replace("r=gos('00b9c544'","r=(lambda *a:0)('00b9c544'")
exec(src)
A0='if (mparams.gm == 0) mparams.gm = (mstate)m; { int r = sys_lwmutex_create(&mparams.gm->mutex, g_011bf108_); if (r) ABORT;'
assert A0 in F
b=B[2]
AL=[A0,'{ int r; if (mparams.gm == 0) mparams.gm = (mstate)m; r = sys_lwmutex_create(&mparams.gm->mutex, g_011bf108_); if (r) ABORT;',
'{ struct malloc_params* p = &mparams; int r; if (p->gm == 0) p->gm = (mstate)m; r = sys_lwmutex_create(&p->gm->mutex, g_011bf108_); if (r) ABORT;',
'{ mstate g = mparams.gm; int r; if (g == 0) mparams.gm = g = (mstate)m; r = sys_lwmutex_create(&g->mutex, g_011bf108_); if (r) ABORT;',
'{ int r; if (mparams.gm != 0) m = mparams.gm; else mparams.gm = (mstate)m; r = sys_lwmutex_create(&((mstate)m)->mutex, g_011bf108_); if (r) ABORT;',
'{ int r; mstate g; if ((g = mparams.gm) == 0) { g = (mstate)m; mparams.gm = g; } r = sys_lwmutex_create(&g->mutex, g_011bf108_); if (r != 0) ABORT;']
L=([H+SC+F.replace('@B',b).replace(A0,x) for x in AL]+[(H+SC+F.replace('@B',b).replace(A0,x)).replace('mstate volatile gm','mstate gm') for x in AL])

F=comp1((9,L[3]))[1]; bat.show('00ba0d44',bat.norm(bat.parse('\n'.join(F['.fn_00ba0d44']))),1500); F=comp1((9,L[5]))[1]; bat.show('00ba0d44',bat.norm(bat.parse('\n'.join(F['.fn_00ba0d44']))),1500)
