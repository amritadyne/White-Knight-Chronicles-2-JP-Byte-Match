// flags: -O2
// Copy-constructs a record that ends in a std::vector of 4-byte elements.
/* The game's std::vector (Dinkumware layout: allocator, first, last, end) for
   elements without a destructor, as the code at 0xc2f000-0xc3a000 uses it
   ("// flags: -O2"). The iterator holds a union, which keeps GCC from
   splitting it into scalars: its value is copied once, at function entry.
   GV_COPY_CALL: the string's copy constructor is a call (fn_00c2fbd0). */
#include "wkc2.h"
#define GV_AI __attribute__((always_inline))
typedef __SIZE_TYPE__ gv_size;
extern "C" void* fn_00bc3620(gv_size size, gv_size align);
void operator delete(void* p) throw() __asm__("fn_01056574");
void operator delete(void* p, void* q) throw() __asm__("fn_00bc39d0");
inline void* operator new(gv_size, void* p) throw() { return p; }

namespace std {
struct exception {
    exception() throw() {}
    virtual ~exception() throw();
    virtual const char* what() const throw();
};
struct string {
    int _Alval;
    union { char _Buf[16]; char* _Ptr; } _Bx;
    u32 _Mysize;
    u32 _Myres;
    string(const char* s) __asm__("fn_00c226e0");
#ifdef GV_COPY_CALL
    string(const string& r) __asm__("fn_00c2fbd0");
#else
    string(const string& r) { _Tidy(); assign(r, 0, (u32)-1); }
#endif
    ~string() { _Tidy(true); }
    void _Tidy(bool built = false, u32 n = 0) throw() __asm__("fn_00c2eef4");
    string& assign(const string& r, u32 pos, u32 n) __asm__("fn_00bd78d8");
};
struct logic_error : exception {
    string _Str;
    explicit logic_error(const string& m) : _Str(m) {}
    virtual ~logic_error() throw();
    virtual const char* what() const throw();
};
struct length_error : logic_error {
    explicit length_error(const string& m) : logic_error(m) {}
    virtual ~length_error() throw();
};
}

template <class T> struct Vec {
    int al;
    T *f, *l, *e;

    static T* allocate(u32 n) { return (T*)fn_00bc3620(n * sizeof(T), __alignof__(T)); }
    static void deallocate(T* p, u32) { ::operator delete(p); }
    GV_AI static void construct1(T* p, const T& v) { new (p) T(v); }
    static void construct(T* p, const T& v) __asm__("fn_00c2ee04");
    static void destroy1(const T* p) { p->~T(); }
    GV_AI static void destroyr(T* a, T* b) { for (; a != b; ++a) destroy1(a); }
    GV_AI static void destroy(T* a, T* b) { destroyr(a, b); }
    void xlen() const { throw std::length_error("vector<T> too long"); }
    u32 size() const { return f == 0 ? 0 : l - f; }
    u32 capacity() const { return f == 0 ? 0 : e - f; }
    u32 max_size() const { u32 n = (u32)-1 / sizeof(T); return 0 < n ? n : 1; }

    GV_AI static T* ucopy(T* a, T* b, T* d)
    {
        T* nx = d;
        try {
            for (; a != b; a++, d++)
                construct(d, *a);
        } catch (...) {
            for (; nx != d; nx++)
                destroy1(nx);
            throw;
        }
        return d;
    }
    GV_AI static void ufilln(T* a, u32 n, const T& v)
    {
        T* nx = a;
        try {
            for (; 0 < n; --n, ++a)
                construct(a, v);
        } catch (...) {
            destroy(nx, a);
            throw;
        }
    }
    GV_AI static T* ufill(T* p, const u32 n, const T& v) { ufilln(p, n, v); T* r = p + n; return r; }
    GV_AI static void fill(T* a, T* b, const T& v) { T* q = a; for (; q != b; ++q) *q = v; }
    GV_AI static void copyb(T* a, T* b, void* d_) { T* d = (T*)d_; while (a != b) *--d = *--b; }

    GV_AI static T* uc2(const T* a, const T* b, T* d) { return ucopy((T*)a, (T*)b, d); }
    struct It {
        T* p;
        It() {}
        It(T* q) { p = q; }
    };
    GV_AI static T* uc3(It a, It b, T* d) { return ucopy(a.p, b.p, d); }
    GV_AI static T* uc4(It a, It b, T* d) { for (; a.p != b.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* uc5(const T* a, const T* b, T* d) { for (; a != b; ++d, ++a) construct(d, *a); return d; }
    GV_AI static T* uc6(It a, It b, T* d) { T* q = d; T* s = a.p; for (; s != b.p; ++s, ++q) construct(q, *s); return q; }
    static bool ne(const It& a, const It& b) { return a.p != b.p; }
    static bool en(const It& a, const It& b) { return b.p != a.p; }
    static bool eqq(const It& a, const It& b) { return b.p == a.p; }
    GV_AI static T* u8(It a, It b, T* d) { for (; b.p != a.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* u9(It a, It b, T* d) { for (; ne(a, b); ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* u10(It a, It b, T* d) { for (; !eqq(b, a); ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* u11(It a, It b, T* d) { if (a.p != b.p) do { construct(d, *a.p); ++a.p; ++d; } while (b.p != a.p); return d; }
    GV_AI static T* u12(It a, It b, T* d) { while (a.p != b.p) { construct(d, *a.p); d++; a.p++; } return d; }
    GV_AI static T* u13(It a, It b, T* d) { for (; a.p != b.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* u14(It a, const It& b, T* d) { for (; a.p != b.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* u15(It a, T* b, T* d) { for (; a.p != b; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* w1(It a, It b, T* d) { for (; a.p != b.p; a.p++, d++) construct(d, *a.p); return d; }
    GV_AI static T* w2(It a, It b, T* d) { for (; a.p != b.p; ++d) construct(d, *a.p++); return d; }
    static It pp(It& x) { It t = x; ++x.p; return t; }
    GV_AI static T* w3(It a, It b, T* d) { for (; a.p != b.p; pp(a), ++d) construct(d, *a.p); return d; }
    GV_AI static T* w4(It a, It b, T* d) { for (; a.p != b.p; ++d) { construct(d, *a.p); a = It(a.p + 1); } return d; }
    static It& pq(It& x) { ++x.p; return x; }
    GV_AI static T* w5(It a, It b, T* d) { for (; a.p != b.p; pq(a), ++d) construct(d, *a.p); return d; }
    GV_AI static T* w6(It a, It b, T* d) { for (It c = a; c.p != b.p; ++c.p, ++d) construct(d, *c.p); return d; }
    GV_AI static T* w7(It a, It b, T* d) { for (It c = a; c.p != b.p; pq(c), ++d) construct(d, *c.p); return d; }
    static bool nq(It a, It b) { return a.p != b.p; }
    GV_AI static T* w8(It a, It b, T* d) { for (; nq(a, b); ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T* w9(It a, It b, T* d) { for (; nq(a, b); pq(a), ++d) construct(d, *a.p); return d; }
    static const T& dv(It x) { return *x.p; }
    static const T& dr(const It& x) { return *x.p; }
    static T* gp(It x) { return x.p; }
    static T* gr(const It& x) { return x.p; }
    static bool nv(It x, It y) { return x.p != y.p; }
    static bool nr(const It& x, const It& y) { return x.p != y.p; }
    static bool ev(It x, It y) { return x.p == y.p; }
    static bool er(const It& x, const It& y) { return x.p == y.p; }
    static It& ir(It& x) { ++x.p; return x; }
    static It& ia(It& x, int n) { x.p += n; return x; }
    static It ip(It x, int n) { x.p += n; return x; }
    static It io(It& x) { It t = x; ++x.p; return t; }
    static T* nx(T* q) { return q + 1; }
    static T* nx2(It q) { return q.p + 1; }
    static void construct1x(T* p, const T& v) { construct(p, v); } static void construct1y(T*& p, const T& v) { construct(p++, v); } static void dx(T* p) { destroy1(p); } GV_AI static T* z1(It a, It b, T* d) { T* nx = d; try { for (; a.p != b.p; ir(a), d++) construct(d, a.p[0]); } catch (...) { for (; nx != d; nx++) destroy1(nx); throw; } return d; } GV_AI static T* z(It a, const It& b, T* d) { return z1(a, b, d); }
    static T* base(const It& i) { return i.p; }
    Vec(const Vec& r) { if (buy(r.size())) { try { l = z(It(r.f), It(r.l), f); } catch (...) { tidy(); throw; } } }
    void tidy() __asm__("fn_00c35800"); void tidy_() { if (f) { destroy(f, l); deallocate(f, e - f); } f = l = e = 0; }
    void xl() const __asm__("fn_00c326ec");
    bool buy(u32 n) { f = 0; l = 0; e = 0; if (n == 0) return false; else if (max_size() < n) xl(); else { f = allocate(n); l = f; e = f + n; } return true; }
    void insert_n(It w, u32 n, const T& v);
};

template <class T> void Vec<T>::insert_n(It w, u32 n, const T& v)
{
    T* pw = base(w);
    T tmp(v);
    u32 cap = capacity();
    if (n == 0)
        ;
    else if (max_size() - size() < n)
        xlen();
    else if (cap < size() + n) {
        cap = max_size() - cap / 2 < cap ? 0 : cap + cap / 2;
        if (cap < size() + n)
            cap = size() + n;
        T* nv = allocate(cap);
        T* p = nv;
        try {
            p = ucopy(f, pw, nv);
            p = ufill(p, n, tmp);
            ucopy(pw, l, p);
        } catch (...) {
            destroy(nv, p);
            deallocate(nv, cap);
            throw;
        }
        n += size();
        if (f != 0) {
            destroy(f, l);
            deallocate(f, e - f);
        }
        e = nv + cap;
        l = nv + n;
        f = nv;
    } else if ((u32)(l - base(w)) < n) {
        ucopy(base(w), l, base(w) + n);
        try {
            ufill(l, n - (l - base(w)), tmp);
        } catch (...) {
            destroy(pw + n, l + n);
            throw;
        }
        l += n;
        fill(pw, l - n, tmp);
    } else {
        T* old;
        old = l;
        l = ucopy(old - n, old, l);
        copyb(base(w), old - n, old);
        fill(pw, base(w) + n, tmp);
    }
}
struct E { u32 a, b, c; struct Sub { char c[16]; ~Sub() __asm__("fn_00c2f8d8"); } s; E(const E& o) __asm__("fn_00c2ee04"); ~E() { } };
struct Y { u32 a; u8 b; u32 c; };
struct X { Y y; Vec<E> v; };
extern "C" void fn_00c36200(X* p, const X& o) { new (p) X(o); }
