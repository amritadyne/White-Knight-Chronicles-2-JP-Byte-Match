import hz4; from hz4 import *
D=dict(F['00b16bcc']); F.clear()
import itertools
CT='u32 ty = 0, f4 = 0, kt = 0, vt = 0, f6 = 0;'
for k in ('ax','bx','fx'):
  z=D[k]; assert CT in z
  # order of declarations, position of the range test, early-return shape
  A_('00b16bcc',k+'0',z)
  A_('00b16bcc',k+'1',z.replace(CT,'').replace('stub_K* f(void* t, Rd* r, u32 dm) {','stub_K* f(void* t, Rd* r, u32 dm) { '+CT))
  for o in itertools.permutations(('f4 = 0','kt = 0','vt = 0','f6 = 0')):
    A_('00b16bcc',k+''.join(x[:2] for x in o),z.replace(CT,'u32 ty = 0, %s;'%', '.join(o)))
if __name__=='__main__': main()
