import hz7; from hz7 import *
D=dict(F['00b16bcc']); F.clear()
z=D['200u1w0']
OPN=z[z.index('stub_K* f('):]
m27='case 27: if (r->v2()) { Bq q;'; print(m27 in z)
V1={'0':lambda t:t,
# one owner object for the whole loop body / shared function for both cases
'a':lambda t:t.replace('switch (kd) {','Bq q; switch (kd) {').replace('{ Bq q; switch (kt)','{ switch (kt)').replace('{ Bq q; switch (vt)','{ switch (vt)'),
'b':lambda t:t.replace('q.p','q').replace('{ Bq q; switch (kt)','{ u8* q = 0; switch (kt)').replace('{ Bq q; switch (vt)','{ u8* q = 0; switch (vt)').replace('fn_00b234b8(o->a32, q, n); }','try { fn_00b234b8(o->a32, q, n); } catch (...) { if (q) fn_00bc8190(q); throw; } if (q) fn_00bc8190(q); }').replace('fn_00b234b8(o->a40, q, n); }','try { fn_00b234b8(o->a40, q, n); } catch (...) { if (q) fn_00bc8190(q); throw; } if (q) fn_00bc8190(q); }'),
'c':lambda t:t.replace('{ Bq q; switch (kt)','{ u8* w = 0; switch (kt)').replace('{ Bq q; switch (vt)','{ u8* w = 0; switch (vt)').replace('q.p','w').replace('fn_00b234b8(o->a32, w,','Bq q(w); fn_00b234b8(o->a32, w,').replace('fn_00b234b8(o->a40, w,','Bq q(w); fn_00b234b8(o->a40, w,'),
'd':lambda t:t.replace('{ Bq q; switch (kt)','{ u8* w = 0; switch (kt)').replace('{ Bq q; switch (vt)','{ u8* w = 0; switch (vt)').replace('q.p','w').replace('fn_00b234b8(o->a32, w,','Bq q(w); fn_00b234b8(o->a32, q.p,').replace('fn_00b234b8(o->a40, w,','Bq q(w); fn_00b234b8(o->a40, q.p,'),
}
V1['e']=lambda t:V1['c'](t).replace('{ u8* w = 0;','{ w = 0;').replace('u32 ty = 0,','u8* w; u32 ty = 0,')
V1['g']=lambda t:V1['c'](t).replace('{ u8* w = 0;','{ w = 0;').replace('switch (kd) {','u8* w; switch (kd) {')
V1['h']=lambda t:t.replace('switch (kd) {','u8* w = 0; switch (kd) {').replace('{ Bq q; switch (kt)','{ switch (kt)').replace('{ Bq q; switch (vt)','{ switch (vt)').replace('q.p','w').replace('fn_00b234b8(o->a32, w,','Bq q(w); fn_00b234b8(o->a32, w,').replace('fn_00b234b8(o->a40, w,','Bq q(w); fn_00b234b8(o->a40, w,')
# o->f28 variable shared
for k,g in V1.items():
  for c in ('x','w'):
    t=g(z).replace(CV['w'],CV[c])
    A_('00b16bcc',k+c+'0',t)
    A_('00b16bcc',k+c+'1',t.replace('stub_K* o = new stub_K; fn_00b2365c','stub_K* o; o = new stub_K; fn_00b2365c'))
    A_('00b16bcc',k+c+'2',t.replace('while (r->nx(0))','for (; r->nx(0);)'))
if __name__=='__main__': main()
