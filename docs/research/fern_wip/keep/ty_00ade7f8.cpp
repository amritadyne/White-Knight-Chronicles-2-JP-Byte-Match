struct Tm { int s, mi, h, d, m, y, w, yd, i; };
extern int off __asm__("lbl_015502a0");
extern "C" s64 fn_00bcdda0(Tm*);
bool f(const Tm* p, s64* o) { Tm t = *p; u8 k = false; s64 r = fn_00bcdda0(&t); if (r != -1) { k = true; *o = (r + off) * 1000000000LL; } else if (p->y > 99) *o = 0x7fffffffffffffffLL; else *o = 1; return k; }