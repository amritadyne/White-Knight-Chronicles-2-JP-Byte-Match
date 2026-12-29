exec(open('/tmp/claude-0/nm.py').read())
t=open('/tmp/claude-0/ol3/bd08_12.cpp').read()
b=t.split('//BODY\n')[1] if '//BODY\n' in t else t
i=b.index('static inline void fl_('); j=b.index('\n',i)
b=b[:i]+'''static inline void fl_(D* d, const X* x, const int& k) { fn_00bc2f30(d, 0, 160); if (!x) return; const Z* z = &x->z; Bi& w = d->b; d->k72 = k; cp(d->c76, z->c32); d->k132 = z->a; d->k136 = z->b; @@1 d->b128 = z->b154; d->b129 = z->b155; cp(d->c1, z->c12); cp(d->c21, z->c104); cp(d->c108, z->c64); @@2 @@3 if (@@4) { d->k140 = z->k160; d->b144 = z->b157; } else cp(d->c140, z->c84); }'''+b[j:]
import re
b=re.sub(r'u8 b154, b155;.*?u8 b157;','u8 b154, b155; u8 b_; u8 b157;',b)
if 'g5()' not in b: b=b.replace('u8 y6:2, y5:1, y4:1, y3:1, y2:1, y1:1, y0:1;','u8 y6:2, y5:1, y4:1, y3:1, y2:1, y1:1, y0:1; int g5() const { return y5; }',1)
b=b.replace('int g5() const { return y5; }','int g5() const { return y5; } bool h5() const { return y5; } @@R r5() const { return y5; } @@R r4() const { return y4; } void s3(@@R x) { y3 = x; } void s5(@@R x) { y5 = x; } void t3(@@R x) { if (x) y3 = 1; else y3 = 0; } void t5(@@R x) { if (x) y5 = 1; else y5 = 0; }',1)
W('0010bd08',b,flags='-O2',alts=[('@@1',['d->b.y1 = 1;','Bi q = d->b; q.y1 = 1; d->b = q;','Bi q = w; q.y1 = 1; w = q;','w.y1 = 1;']),('@@2',['q.t3(z->b_ & 32); d->b = q;','if (z->b_ & 32) d->b.y3 = 1; else d->b.y3 = 0;','q.t3(z->b_ & 32); w = q;','w.t3(z->b_ & 32);','d->b.t3(z->b_ & 32);']),('@@3',['w.t5(z->b_ & 16);','if (z->b_ & 16) w.y5 = 1; else w.y5 = 0;']),('@@4',['w.r5() == 1','(w.r5() & 1)','w.r5()','d->b.r5()']),('@@R',['bool','u32','u64'])],mx=900,show=60)
