import z4; from z4 import *
o5=dict(F['00b5f340']); F.clear()
import re
def shv(t,where):
  t=t.replace('{ int v; if','{ if'); return t.replace(where,where+' int v;',1)
for i in range(6):
  t=o5['0%d'%i]; p=D3[i]; assert p in t
  A_('00b5f340',str(i)+'v',shv(t,p))
  A_('00b5f340',str(i)+'w',t.replace('{ int v; if','{ if').replace(p,'int v; '+p,1))
  sp=' '.join('u16 %s;'%c.strip() for c in p[4:-1].split(','))
  A_('00b5f340',str(i)+'x',t.replace('{ int v; if','{ u32 v; if').replace('r, &v','r, (int*)&v'))
  A_('00b5f340',str(i)+'m',t.replace('u8 m = 0;','m = 0;').replace(p,p+' u8 m;',1))
  A_('00b5f340',str(i)+'c',t.replace('{ int v; if (fn_00ae3b08','{ int c; if (fn_00ae3b08').replace('fn_00ae3b08(r, &v','fn_00ae3b08(r, &c').replace('t->put<u8>(4, v)','t->put<u8>(4, c)').replace('t->put<u8>(1, v)','t->put<u8>(1, c)').replace('t->put<u8>(2, v)','t->put<u8>(2, c)').replace('t->put<u8>(6, v)','t->put<u8>(6, c)'))
  # single vars in different places
  for j,(first,rest) in enumerate((([0],[1,2]),([1],[0,2]),([2],[0,1]))):
    n=[c.strip() for c in p[4:-1].split(',')]
    A_('00b5f340',str(i)+'s%d'%j,t.replace(p,'u16 %s, %s;'%(n[rest[0]],n[rest[1]]),1).replace('t->cur->cnt = 0; t->cur->pm','u16 %s; t->cur->cnt = 0; t->cur->pm'%n[first[0]],1))
  q=re.search(r'u32 fc = 7; u32 rf = 0; ',t).group(0)
  A_('00b5f340',str(i)+'u',t.replace('Su s; s.b','s.b').replace(p,p+' Su s;',1))
if __name__=='__main__': main()
