import t8; from t8 import *
b=dict(F['00b16784'])['00']; F.clear()
CA='fn_00b0bc8c(q, k, ty, n, off); off += m * n;'
Q1='Q* q = new Q;'; assert Q1 in b
ad2('0',b)
ad2('a',b.replace('fn_00c6e4fc(&o->l, Op((Rx*)q));','{ Op w((Rx*)q); fn_00c6e4fc(&o->l, w); }'))
ad2('b',b.replace(CA,'fn_00b0bc8c(q, k, ty, n, off); u32 z2 = m * n; off += z2;'))
ad2('c',b.replace('u8 g1() { u8 v; v16(&v, 1); return v; }','u32 g1() { u8 v; v16(&v, 1); return v; }').replace('u8 n = r->g1();','u32 n = r->g1();'))
ad2('d',b.replace('u8 g1() { u8 v; v16(&v, 1); return v; }','int g1() { u8 v; v16(&v, 1); return v; }').replace('u8 n = r->g1();','int n = r->g1();'))
ad2('e',b.replace('u32 off = 0;','int off = 0;'))
ad2('f',b.replace(CA,'q->ad(k, ty, n, off); off += m * n;').replace('Q() : f8','void ad(u16 a, u8 b, u8 c, u16 d) { fn_00b0bc8c(this, a, b, c, d); } Q() : f8'))
ad2('g',b.replace(CA,'fn_00b0bc8c(q, k, ty, n, off); m *= n; off += m;'))
ad2('h',b.replace(CA,'fn_00b0bc8c(q, k, ty, n, off); n *= m; off += n;').replace('u8 n = r->g1();','u32 n = r->g1();'))
ad2('i',b.replace('u32 m = 0;','').replace('u8 n = r->g1();','u8 n = r->g1(); u32 m; switch (ty) { case 0: case 1: case 2: case 3: case 4: case 5: case 6: case 7: m = tb_00b16784[ty]; break; default: m = 0; }').replace('if (ty <= 7) m = tb_00b16784[ty];',''))
ad2('j',b.replace('u8 n = r->g1();','u8 n; r->v16(&n, 1);'))
ad2('k',b.replace(Q1,'Op hh; Q* q = new Q; hh = Op((Rx*)q);'))
if __name__=='__main__': main()
