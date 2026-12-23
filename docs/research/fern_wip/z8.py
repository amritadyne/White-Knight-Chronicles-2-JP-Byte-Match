import z7; from z7 import *
F.clear()
I0=['case 0: t->put<u8>(7, 0); break;','case 1: t->put<u8>(7, 1); t->put<u8>(8, 5); break;','case 2: t->put<u8>(7, 1); t->put<u8>(8, 4); break;']
OLD=' '.join(I0)
for i in range(6):
  t=o5['0%d'%i]; assert OLD in t
  for j,p in enumerate(itertools.permutations(I0)):
    A_('00b5f340','%dp%d'%(i,j),t.replace(OLD,' '.join(p)))
  A_('00b5f340','%dq'%i,t.replace('switch ((u32)v) { '+OLD+' }','if (v == 0) { t->put<u8>(7, 0); } else if (v == 1) { t->put<u8>(7, 1); t->put<u8>(8, 5); } else if (v == 2) { t->put<u8>(7, 1); t->put<u8>(8, 4); }'))
  A_('00b5f340','%dr'%i,t.replace('int v; if (fn_00ae4ec4(r, &v, 1, x, b)) { switch ((u32)v)','int v; if (fn_00ae4ec4(r, &v, 1, x, b)) { u8 z = 1; switch ((u32)v)').replace('t->put<u8>(7, 1)','t->put<u8>(7, z)'))
if __name__=='__main__': main()
