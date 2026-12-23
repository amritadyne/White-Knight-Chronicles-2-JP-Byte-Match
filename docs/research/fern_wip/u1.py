import t9; from t9 import *
b=dict(F['00b16784'])['j']; F.clear()
CA='fn_00b0bc8c(q, k, ty, n, off); off += m * n;'; assert CA in b
AF='u8 n; r->v16(&n, 1);'; TT='if (ty <= 7) m = tb_00b16784[ty];'; assert AF in b and TT in b
ad2('0',b)
ad2('a',b.replace(CA,'fn_00b0bc8c(q, k, ty, n, off); off = (u16)(off + m * n);'))
ad2('b',b.replace('u32 off = 0;','u16 off = 0;'))
ad2('c',b.replace('u32 m = 0;','int m = 0;').replace(CA,'fn_00b0bc8c(q, k, ty, n, off); off += m * (int)n;'))
ad2('d',b.replace(CA,'if (n) { fn_00b0bc8c(q, k, ty, n, off); off += m * n; }'))
S2='struct Dd { u16 k; u8 ty; u32 m; };'
ad2('e',b.replace('u32 m = 0;','').replace(AF,'u32 m = tsz(ty); '+AF).replace(TT,'').replace('void f(T* t','static inline u32 tsz(u8 t) { return t <= 7 ? tb_00b16784[t] : 0; }\nvoid f(T* t'))
ad2('f',b.replace('u32 m = 0;','').replace(TT,'u32 m = tsz(ty);').replace('void f(T* t','static inline u32 tsz(u8 t) { return t <= 7 ? tb_00b16784[t] : 0; }\nvoid f(T* t'))
ad2('g',b.replace('u32 m = 0;','').replace(TT,'u32 m; tsz(ty, m);').replace('void f(T* t','static inline void tsz(u8 t, u32& m) { if (t > 7) { m = 0; return; } m = tb_00b16784[t]; }\nvoid f(T* t'))
ad2('h',b.replace('u32 m = 0;','').replace(TT,'').replace(CA,'fn_00b0bc8c(q, k, ty, n, off); u32 m = 0; if (ty <= 7) m = tb_00b16784[ty]; off += m * n;'))
ad2('i',b.replace(CA,'fn_00b0bc8c(q, k, ty, n, off); for (u32 z = 0; z < 1; z++) off += m * n;'))
ad2('j',b.replace(CA,'fn_00b0bc8c(q, k, ty, n, off); off += n ? m * n : 0;'))
ad2('k',b.replace('u8 ty;','u8 ty; u8 n;').replace(AF,'r->v16(&n, 1);'))
ad2('l',b.replace('extern const u32 tb','extern const int tb').replace('u32 m = 0;','int m = 0;'))
if __name__=='__main__': main()
