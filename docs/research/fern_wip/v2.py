import v1; from v1 import *
o13=dict(F['00b13c18']); o15=dict(F['00b15308']); F.clear()
CL='fn_00b20fdc(h->o, h->a, h->b, k, v)'
for w in ('w00','f00'):
  b=o13[w].replace('void* o; int a, b;','void* o; u32 a, b;').replace('fn_00b20fdc(void*, int, int, int, int)','fn_00b20fdc(void*, u32, u32, u32, u32)')
  I='void f(void*,'
  A_('00b13c18',w+'0',b)
  A_('00b13c18',w+'1',b.replace(CL,'st(o, a, bb, k, v)').replace(I,'static inline void st(void* o, const u32& a, const u32& b, u32 k, u32 v) { fn_00b20fdc(o, a, b, k, v); }\n'+I).replace('u16 k, x, b;','void* o = h->o; u32& a = h->a; u32& bb = h->b; u16 k, x, b;'))
  A_('00b13c18',w+'2',b.replace(CL,'fn_00b20fdc(o, a, bb, k, v)').replace('u16 k, x, b;','void* o = h->o; u32& a = h->a; u32& bb = h->b; u16 k, x, b;'))
  A_('00b13c18',w+'3',b.replace(CL,'st(h->o, h->a, h->b, k, v)').replace(I,'static inline void st(void* o, const u32& a, const u32& b, u32 k, u32 v) { fn_00b20fdc(o, a, b, k, v); }\n'+I))
  A_('00b13c18',w+'4',b.replace(CL,'fn_00b20fdc(o, *a, *bb, k, v)').replace('u16 k, x, b;','void* o = h->o; u32* a = &h->a; u32* bb = &h->b; u16 k, x, b;'))
  A_('00b13c18',w+'5',b.replace(CL,'fn_00b20fdc((void*)o, a, bb, k, v)').replace('u16 k, x, b;','u32 o = (u32)h->o; u32& a = h->a; u32& bb = h->b; u16 k, x, b;'))
def ab(t): return t
for w in ('w001','f001','f000'):
  b=o15[w]
  A_('00b15308',w,b)
  c=b.replace('u16 k, b, x;','u16 k, x, b;').replace('(r, &k, &x, &b)','(r, &k, &b, &x)').replace('(r, &v, 1, x, b)','(r, &v, 1, b, x)').replace('x == 1','b == 1').replace('fn_00ae4e2c(r, b)','fn_00ae4e2c(r, x)')
  A_('00b15308',w+'s',c)
  A_('00b15308',w+'r',c.replace(' {} };\nstruct Kf','{} };\nstruct Kf').replace('push(Ki(k, v))','push(Ki(k, v))').replace('if (fn_00ae4ec4','if (fn_00ae4ec4'))
if __name__=='__main__': main()
