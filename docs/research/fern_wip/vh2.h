
template <class T> struct Vec {
  int al; T *f, *l, *e;
  static T* allocate(u32 n) { return (T*)fn_00bc3620(n * sizeof(T), __alignof__(T)); }
  static void deallocate(T* p, u32) { ::operator delete(p); }
  static void construct(T* p, const T& v) { new (p) T(v); }
  static void destroy1(void* p) { ((T*)p)->~T(); }
  static void destroy(T* a, T* b) { for (; a != b; ++a) destroy1(a); }
  void xlen() const __asm__("fn_00c3118c");
  u32 size() const { return f == 0 ? 0 : l - f; }
  u32 capacity() const { return f == 0 ? 0 : e - f; }
  u32 max_size() const { u32 n = (u32)-1 / sizeof(T); return 0 < n ? n : 1; }
  GV_AI static T* ucopy(T* a, T* b, T* d) {
    T* nx = d;
    try { for (; a != b; ++d, ++a) construct(d, *a); }
    catch (...) { for (; nx != d; ++nx) destroy1(nx); throw; }
    return d;
  }
  GV_AI static void ufilln(T* a, u32 n, const T& v) {
    T* nx = a;
    try { for (; 0 < n; --n, ++a) construct(a, v); }
    catch (...) { for (; nx != a; ++nx) destroy1(nx); throw; }
  }
  GV_AI static T* ufill(T* p, u32 n, const T& v) { ufilln(p, n, v); return p + n; }
  static void fill(T* a, T* b, const T& v) { for (; a != b; ++a) *a = v; }
  static void copyb(T* a, T* b, T* d) { while (a != b) *--d = *--b; }
  struct Ic { T* p; Ic() {} Ic(T* q) { p = q; } Ic& operator+=(int n) { p += n; return *this; } Ic& operator-=(int n) { return *this += -n; } int operator-(const Ic& r) const { return p - r.p; } };
  struct It : Ic { It() {} It(T* q) : Ic(q) {} It& operator+=(int n) { (*(Ic*)this) += n; return *this; } It operator+(int n) const { It t = *this; return t += n; } int operator-(const Ic& r) const { return (*(Ic*)this) - r; } };
  GV_AI It begin() { return It(f); }
  GV_AI It insert(It w, const T& v) { u32 o = size() == 0 ? 0 : w - begin(); insert_n(w, 1, v); return begin() + o; }
  It end() { return It(l); }
  static T* base(It i) { return i.p; }
  void insert_n(It w, u32 n, const T& v);
  void push_back(const T& v) { if (size() < capacity()) l = ufill(l, 1, v); else insert(end(), v); }
};
template <class T> void Vec<T>::insert_n(It w, u32 n, const T& v) {
  T tmp(v, typename T::Inl());
  u32 cap = capacity();
  if (n == 0) ;
  else if (max_size() - size() < n) xlen();
  else if (cap < size() + n) {
    cap = max_size() - cap / 2 < cap ? 0 : cap + cap / 2;
    if (cap < size() + n) cap = size() + n;
    T* nv = allocate(cap); T* p = nv;
    try { p = ucopy(f, base(w), nv); p = ufill(p, n, tmp); ucopy(base(w), l, p); }
    catch (...) { destroy(nv, p); deallocate(nv, cap); throw; }
    n += size();
    if (f != 0) { destroy(f, l); deallocate(f, e - f); }
    e = nv + cap; l = nv + n; f = nv;
  } else if ((u32)(l - base(w)) < n) {
    ucopy(base(w), l, base(w) + n);
    try { ufill(l, n - (l - base(w)), tmp); }
    catch (...) { destroy(base(w) + n, l + n); throw; }
    l += n;
    fill(base(w), l - n, tmp);
  } else {
    T* old = l;
    l = ucopy(old - n, old, l);
    copyb(base(w), old - n, old);
    fill(base(w), base(w) + n, tmp);
  }
}
