TB='''template<int N> struct It { u32 d[N]; u32 key; u16 w, idx; };
template<class T> struct Tb { u16 hd, k2, n, z6; u32 z8; T** d; u32 off; u32 z20[8];
 T* at(u32 i) const { return i ? *d + (i - 1) : 0; }
 T* fst() const { return at(hd); }
 u16* ix() const { return (u16*)((char*)*d + off); }
 T* idx(u32 i) const { return at(ix()[i]); }
 u32 fi(u32 k) const { u32 c = n; if (c) { const u16* x = ix(); T* b = *d; u32 lo = 0; u32 hi = c - 1; while (lo <= hi) { int m = lo + ((hi - lo) >> 1); T* e = (x[m] ? b + (x[m] - 1) : 0); if (k == e->key) { int j = m; for (; j > 0; j--) { T* p = (x[j - 1] ? b + (x[j - 1] - 1) : 0); if (k != p->key) break; } return j; } if (k < e->key) { if (m <= 0) break; hi = m - 1; } else lo = m + 1; } } return 0xffff; }
 T* find(u32 k) const { if (at(hd)) { u32 i = fi(k); if (i < n) return idx(i); } return 0; }
 T* next(T* e) const { T* p = 0; u32 i = e->idx; if ((u32)n - 1 > i) { const u16* x = ix() + i; p = at(x[1]); if (p->key != e->key) return 0; } return p; } };
'''
