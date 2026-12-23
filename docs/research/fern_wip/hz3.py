import hz2; from hz2 import *
z=dict(F['00b16bcc'])['ya0']; F.clear()
o27='Bq q; if (kt == 1) q.p = sw2(p, n); fn_00b234b8(o->a32, q.p, n);'; assert o27 in z
i=z.index('Bq q; if (vt == 1) {'); j=z.index('fn_00b234b8(o->a40, q.p, n);',i)+len('fn_00b234b8(o->a40, q.p, n);'); o28=z[i:j]

sw=o28[o28.index('u32 z[32]'):o28.index('} fn_00b234b8')]
FS={
'a':('static inline u8* k27(const u8* p, u32 n, u32 t) { u8* r = 0; if (t == 1) r = sw2(p, n); return r; }\nstatic inline u8* k28(const u8* p, u32 n, u32 t, u32 ty) { u8* r = 0; if (t == 1) { %s } return r; }\n'%sw.replace('q.p','r'),'Bq q; q.p = k27(p, n, kt); fn_00b234b8(o->a32, q.p, n);','Bq q; q.p = k28(p, n, vt, ty); fn_00b234b8(o->a40, q.p, n);'),
'b':('static inline u8* k27(const u8* p, u32 n, u32 t) { switch (t) { case 1: return sw2(p, n); } return 0; }\nstatic inline u8* k28(const u8* p, u32 n, u32 t, u32 ty) { switch (t) { case 1: { %s } } return 0; }\n'%sw.replace('if (c) q.p = swn(p, n, z, c);','if (c) return swn(p, n, z, c); break;'),'Bq q; q.p = k27(p, n, kt); fn_00b234b8(o->a32, q.p, n);','Bq q; q.p = k28(p, n, vt, ty); fn_00b234b8(o->a40, q.p, n);'),
'c':('static inline u8* k27(const u8* p, u32 n, u32 t) { if (t != 1) return 0; return sw2(p, n); }\nstatic inline u8* k28(const u8* p, u32 n, u32 t, u32 ty) { if (t != 1) return 0; %s return 0; }\n'%sw.replace('if (c) q.p = swn(p, n, z, c);','if (c) return swn(p, n, z, c);'),'Bq q; q.p = k27(p, n, kt); fn_00b234b8(o->a32, q.p, n);','Bq q; q.p = k28(p, n, vt, ty); fn_00b234b8(o->a40, q.p, n);'),
'd':('static inline u8* k27(const u8* p, u32 n, u32 t) { if (t != 1) return 0; return sw2(p, n); }\nstatic inline u8* k28(const u8* p, u32 n, u32 t, u32 ty) { if (t != 1) return 0; %s }\n'%sw.replace('if (c) q.p = swn(p, n, z, c);','return swn(p, n, z, c);').replace('} u32','}').replace('c = 3; break; }','c = 3; break; default: return 0; }'),'Bq q; q.p = k27(p, n, kt); fn_00b234b8(o->a32, q.p, n);','Bq q; q.p = k28(p, n, vt, ty); fn_00b234b8(o->a40, q.p, n);'),
'e':('','Bq q; switch (kt) { case 1: q.p = sw2(p, n); break; } fn_00b234b8(o->a32, q.p, n);','Bq q; switch (vt) { case 1: { %s break; } } fn_00b234b8(o->a40, q.p, n);'%sw),
}
Q2={'q':BQ,'r':'struct Bq { u8* p; Bq() : p(0) {} Bq(u8* x) : p(x) {} ~Bq() { if (p) fn_00bc8190(p); } };\n'}
for k,(fn,a,b) in FS.items():
  t=z.replace(o27,a).replace(o28,b).replace(BQ,fn+Q2['r'])
  A_('00b16bcc',k+'0',t)
  if 'q.p = k2' in a:
    A_('00b16bcc',k+'1',t.replace('Bq q; q.p = k27(p, n, kt);','Bq q(k27(p, n, kt));').replace('Bq q; q.p = k28(p, n, vt, ty);','Bq q(k28(p, n, vt, ty));'))
    A_('00b16bcc',k+'2',t.replace('Bq q; q.p = k27(p, n, kt); fn_00b234b8(o->a32, q.p, n);','u8* q = k27(p, n, kt); fn_00b234b8(o->a32, q, n); if (q) fn_00bc8190(q);').replace('Bq q; q.p = k28(p, n, vt, ty); fn_00b234b8(o->a40, q.p, n);','u8* q = k28(p, n, vt, ty); fn_00b234b8(o->a40, q, n); if (q) fn_00bc8190(q);'))
if __name__=='__main__': main()
