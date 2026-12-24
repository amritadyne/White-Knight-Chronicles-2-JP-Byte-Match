import sys,re
import my9; from my9 import *
F.clear()
from hc import hc
from mam import main
st=['y->n = 16;','((vf*)y)[1] = *(vf*)v;','y->t = 25;','y->u.i.e = id + 9;','y->u.s.c = 0;','y->u.s.d = 0;']
for nm,pre in (('A','Pk* y = p; p += 2; k++; void* v = fn_00b5b3b0(o, t->b);'),('B','k++; void* v = fn_00b5b3b0(o, t->b); Pk* y = p; p += 2;'),('C','k++; void* v = fn_00b5b3b0(o, t->b); Pk* y = (Pk*)z; z += 32;')):
  s2='void f(C* c, void* o, u32 x, u32 m) { De* e = fn_00b5b350(o, x); const It* t = fn_00b5b394(o, e); %s = (%s)fn_00c62684(c, e->n * 32); u32 k = 0; for (u32 i = 0; i < e->n; i++, t++) { u32 id = t->a; if (!((1 << id) & m)) { %s @@ } } Bf* q = c->b; q->set = false; q->cur = q->last + k * 32; }'%(('char* z','char*',pre) if nm=='C' else ('Pk* p','Pk*',pre))
  import os
  try: os.remove(os.environ['S']+'/hc_00b02894.json')
  except OSError: pass
  hc('00b02894','._Z1fP1CPvjj',SA+HV+X3+s2,st,8)
