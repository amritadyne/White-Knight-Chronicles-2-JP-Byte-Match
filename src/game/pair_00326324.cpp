#include "wkc2.h"
template<int N> struct It { u32 d[N]; u32 key; u16 w, idx; };
template<class T> struct Tb { u16 hd, k2, n, z6; u32 z8; T** d; u32 off; u32 z20[8];
 T* at(u32 i) const { return i ? *d + (i - 1) : 0; }
 T* fst() const { return at(hd); }
 u16* ix() const { return (u16*)((char*)*d + off); }
 T* idx(u32 i) const { return at(ix()[i]); }
 u32 fi(u32 k) const { u32 c = n; if (c) { const u16* x = ix(); T* b = *d; u32 lo = 0; u32 hi = c - 1; while (lo <= hi) { int m = lo + ((hi - lo) >> 1); T* e = (x[m] ? b + (x[m] - 1) : 0); if (k == e->key) { int j = m; for (; j > 0; j--) { T* p = (x[j - 1] ? b + (x[j - 1] - 1) : 0); if (k != p->key) break; } return j; } if (k < e->key) { if (m <= 0) break; hi = m - 1; } else lo = m + 1; } } return 0xffff; }
 T* find(u32 k) const { if (at(hd)) { u32 i = fi(k); if (i < n) return idx(i); } return 0; }
 T* next(T* e) const { u32 i = e->idx; if (i < (u32)n - 1) { T* p = idx(i + 1); if (p->key == e->key) return p; } return 0; } };
struct S { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20(); virtual void v21(); virtual void v22(); virtual void v23(); virtual void v24(); virtual void v25(); virtual void v26(); virtual void v27(); virtual void v28(); virtual void v29(); virtual void v30(); virtual void v31(); virtual void v32(); virtual void v33(); virtual void v34(); virtual void v35(); virtual void v36(); virtual void v37(); virtual void v38(); virtual void v39(); virtual void v40(); virtual void v41(); virtual void v42(); virtual void v43(); virtual void v44(); virtual void v45(); virtual void v46(); virtual bool ok(u32); char p[16]; Tb<It<20> > t; };
extern "C" u32* fn_00326324(S* s, u32 k) { if (!s->ok(k)) return 0; It<20>* e = s->t.find(k); return e ? e->d : 0; }
