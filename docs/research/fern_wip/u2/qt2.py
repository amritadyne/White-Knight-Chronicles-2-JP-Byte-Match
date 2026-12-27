exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
CP='struct Cb { u32 m_0, m_4; u32* p; };\n'
O=[]
E1,E2,E3='((mx << 7) & 0x7fff80)','(mn << 19)','((a << 4) & 0xff0)'
Y='(((i << 5) & 0x1fe0) + 6668) | 0x40000'
tr=['((%s | %s) | %s) | %s','(%s | (%s | %s)) | %s','%s | ((%s | %s) | %s)','%s | (%s | (%s | %s))','(%s | %s) | (%s | %s)']
for E4 in ('(e << 31)','((e & 1) << 31)','(e ? 0x80000000 : 0)','(u32)((u64)e << 31)','((e != 0) << 31)'):
 for p in itertools.permutations((E1,E2,E3,E4)):
  for t_ in tr:
   x=t_%p
   O.append((CP,'u32 y = %s; u32 x = %s; u32* q = c->p; c->p = q + 2; q[1] = x; q[0] = y;'%(Y,x)))
   O.append((CP,'u32* q = c->p; q[0] = %s; q[1] = %s; c->p = q + 2;'%(Y,x)))
A('00b45f44','void* d, Cb* c, u32 i, u32 e, u32 mn, u32 mx, u32 a','PvP2Cbjjjjj',O,'void',600)
