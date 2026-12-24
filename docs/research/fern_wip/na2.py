import mz9; from mz9 import *
F.clear()
from hc import hc
t='void f(T* t, u32 ty, u32 n, u32 v) { if (n > 8) TRAP; @@ fn_00bc80a0(t->data, 0, t->a * t->n); }'
for i,A3 in enumerate(('t->c = 0; t->a = 20; t->d = 12; t->b = 2;','t->c = 0; t->d = 12; t->a = 20; t->b = 2;')):
  ch='if (ty == 3) { %s } else if (ty == 7) { %s } else if (ty == 1) { t->b = 1; t->a = 12; }'%(A3,A3.replace('20','36').replace('b = 2','b = 3').replace('t->b','t->e = 20; t->b'))
  hc('00aff8e4','._Z1fP1Tjjj',SA+MS+t.replace('@@','@@ '+ch),['t->ty = ty;','t->n = n;','t->v = v;','t->a = 0;','t->c = 0;','t->d = 0;','t->e = 0;'],6)
