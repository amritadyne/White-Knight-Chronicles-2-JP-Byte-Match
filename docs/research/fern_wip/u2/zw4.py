from alt import *
s=src('00a2fed8').replace('if (c) g_01531668_->m_60(a, b); else g_01531668_->m_100(a, b);','if (!c) g_01531668_->m_100(a, b); else g_01531668_->m_60(a, b);'); V=[]
for ct in ('int','void*'):
 for r1 in ('void','int','u32','void*'):
  for r2 in ('void','int','u32','void*'): 
   V.append(s.replace('int (*m_60)(u32, u32)','%s (*m_60)(u32, u32)'%r1).replace('void (*m_100)(u32, u32)','%s (*m_100)(u32, u32)'%r2).replace('int c)',ct+' c)').replace('Z1fjji','Z1fjji' if ct=='int' else 'Z1fjjPv'))
run('00a2fed8',V,600)
s=src('00a410f8')
u=s.replace('u32 m_8, m_12;','u32 m_8; u8* m_12;').replace('s->m_8 <= s->m_12','s->m_8 <= (u32)s->m_12').replace('s->m_8 - s->m_12','s->m_8 - (u32)s->m_12').replace('*(u8*)s->m_12','*s->m_12')
run('00a410f8',[u,u.replace('if (*v > 0x7ffe) ER(2) if (*v > 127) {','if (*v > 0x7ffe) ER(2) else if (*v > 127) {'),u.replace('*v > 127','*v >= 128'),u.replace('u32 m_8;','u8* m_8;').replace('s->m_8 <= (u32)s->m_12','s->m_8 <= s->m_12').replace('s->m_8 - (u32)s->m_12','(u32)(s->m_8 - s->m_12)')],1200)
s=pt=None
q=open(S+'/keep/hz_00a4189c.cpp').read()
run('00a4189c',[q.replace('u32 m_8; char','char* m_8; char').replace('s->m_8 <= (u32)s->m_12','s->m_8 <= s->m_12'),q.replace('bool fn_00a400ec','int fn_00a400ec').replace('s->m_8 <= (u32)s->m_12','(u32)s->m_12 >= s->m_8'),q.replace('s8* v)','const s8* v)').replace('PSa','PKa')],500)
