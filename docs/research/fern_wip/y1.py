import x3; from x3 import *
import itertools
F.clear()
H='struct Nd { %s f0, f4, f8; u32 f12, f16; Nd* next; %s }; struct Hd { int f0; int cnt; Nd* head; }; struct Tt { char x[40]; char* base; u32 cap; u32 used; Hd* hd; Nd* cur; %s };\nextern "C" { %s fn_00b63da8(const char*); }\n'
def lp(form,fld,decl):
  b='t->cur->%s = fn_00b63da8(r->v19(b));'%fld
  if form=='w': return decl+' while (fn_00ae4d4c(r, &k, &x, &b)) { if (k == 3) { %s } else fn_00ae4e2c(r, b); }'%b
  if form=='s': return decl+' while (fn_00ae4d4c(r, &k, &x, &b)) { switch (k) { case 3: %s break; default: fn_00ae4e2c(r, b); break; } }'%b
  if form=='f': return decl+' for (bool m = fn_00ae4d4c(r, &k, &x, &b); m; m = fn_00ae4d4c(r, &k, &x, &b)) { switch (k) { case 3: %s break; default: fn_00ae4e2c(r, b); break; } }'%b
D=['u16 %s, %s, %s;'%p for p in itertools.permutations('kxb')]
for ty in ('u32','const char*'):
 for f in 'wsf':
  for i,d in enumerate(D):
   for rt in ('void','int'):
    if ty!='u32' and i: continue
    A_('00b5d300',ty[0]+f+str(i)+rt[0],W+P4+R3+EX+H%(ty,'','',ty)+'%s f(Tt* t, Rd* r) { %s %s }\n// as ._Z1fP2TtP2Rd 00b5d300\n'%(rt,lp(f,'f4',d),'return 0;' if rt=='int' else ''))
if __name__=='__main__': main()
