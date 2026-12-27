from alt import *
exec(open(S+'/u2/zw2.py').read().split("for a in ('00a4163c'")[0].split('\n',1)[1])
s=pt(src('00a4189c'))[0]; print(s[:700])
run('00a4189c',[s.replace('bool fn_00a400ec','int fn_00a400ec'),s.replace('bool fn_00a400ec','int fn_00a400ec').replace('u32 fn_00a400d0','int fn_00a400d0'),s.replace('bool fn_00a400ec','u32 fn_00a400ec'),s.replace('bool fn_00a400ec','u32 fn_00a400ec').replace('(void*, int)','(void*, u32)')],400)
s=src('00a410f8'); print(s[-1400:])
s=src('00a2fed8'); t=s.replace('int c)','void* c)').replace('._Z1fjji','._Z1fjjPv')
V=[]
for r1 in ('void','int','u32','void*','bool'):
 for r2 in ('void','int','u32','void*','bool'): 
  V.append(t.replace('int (*m_60)(u32, u32)','%s (*m_60)(u32, u32)'%r1).replace('void (*m_100)(u32, u32)','%s (*m_100)(u32, u32)'%r2))
run('00a2fed8',V,600); print(t[-500:])
