// Copy-constructs a record that ends in a std::vector of 4-byte elements.
/* The game's std::vector (Dinkumware layout: allocator, first, last, end) for
   elements without a destructor, as the code at 0xc2f000-0xc3a000 uses it
   ("// flags: -O2"). The iterator holds a union, which keeps GCC from
   splitting it into scalars: its value is copied once, at function entry.
   GV_COPY_CALL: the string_00c37664's copy constructor is a call (fn_00c2fbd0). */
#include "wkc2.h"
#define GV_AI __attribute__((always_inline))
typedef __SIZE_TYPE__ gv_size;
extern "C" void* fn_00bc3620(gv_size size, gv_size align);
void operator delete(void* p) throw() __asm__("fn_01056574");
void operator delete(void* p, void* q) throw() __asm__("fn_00bc39d0");
inline void* operator new(gv_size, void* p) throw() { return p; }

namespace std {
struct exception_00c37664 {
    exception_00c37664() throw() {}
    virtual ~exception_00c37664() throw();
    virtual const char* what() const throw();
};
struct string_00c37664 {
    int _Alval;
    union { char _Buf[16]; char* _Ptr; } _Bx;
    u32 _Mysize;
    u32 _Myres;
    string_00c37664(const char* s) __asm__("fn_00c226e0");
#ifdef GV_COPY_CALL
    string_00c37664(const string_00c37664& r) __asm__("fn_00c2fbd0");
#else
    string_00c37664(const string_00c37664& r) { _Tidy(); assign(r, 0, (u32)-1); }
#endif
    ~string_00c37664() { _Tidy(true); }
    void _Tidy(bool built = false, u32 n = 0) throw() __asm__("fn_00c2eef4");
    string_00c37664& assign(const string_00c37664& r, u32 pos, u32 n) __asm__("fn_00bd78d8");
};
struct logic_error_00c37664 : exception_00c37664 {
    string_00c37664 _Str;
    explicit logic_error_00c37664(const string_00c37664& m) : _Str(m) {}
    virtual ~logic_error_00c37664() throw();
    virtual const char* what() const throw();
};
struct length_error_00c37664 : logic_error_00c37664 {
    explicit length_error_00c37664(const string_00c37664& m) : logic_error_00c37664(m) {}
    virtual ~length_error_00c37664() throw();
};
}

template <class T_00c37664> struct Vec_00c37664 {
    int al;
    T_00c37664 *f, *l, *e;

    static T_00c37664* allocate(u32 n) { return (T_00c37664*)fn_00bc3620(n * sizeof(T_00c37664), __alignof__(T_00c37664)); }
    static void deallocate(T_00c37664* p, u32) { ::operator delete(p); }
    GV_AI static void construct1(T_00c37664* p, const T_00c37664& v) { new (p) T_00c37664(v); }
    static void construct(T_00c37664* p, const T_00c37664& v) { construct1(p, v); }
    static void destroy1(const T_00c37664* p) { p->~T_00c37664(); }
    GV_AI static void destroyr(T_00c37664* a, T_00c37664* b) { for (; a != b; ++a) destroy1(a); }
    GV_AI static void destroy(T_00c37664* a, T_00c37664* b) { destroyr(a, b); }
    void xlen() const { throw std::length_error_00c37664("vector<T_00c37664> too long"); }
    u32 size() const { return f == 0 ? 0 : l - f; }
    u32 capacity() const { return f == 0 ? 0 : e - f; }
    u32 max_size() const { u32 n = (u32)-1 / sizeof(T_00c37664); return 0 < n ? n : 1; }

    GV_AI static T_00c37664* ucopy(T_00c37664* a, T_00c37664* b, T_00c37664* d)
    {
        T_00c37664* nx = d;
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
    GV_AI static void ufilln(T_00c37664* a, u32 n, const T_00c37664& v)
    {
        T_00c37664* nx = a;
        try {
            for (; 0 < n; --n, ++a)
                construct(a, v);
        } catch (...) {
            destroy(nx, a);
            throw;
        }
    }
    GV_AI static T_00c37664* ufill(T_00c37664* p, const u32 n, const T_00c37664& v) { ufilln(p, n, v); T_00c37664* r = p + n; return r; }
    GV_AI static void fill(T_00c37664* a, T_00c37664* b, const T_00c37664& v) { T_00c37664* q = a; for (; q != b; ++q) *q = v; }
    GV_AI static void copyb(T_00c37664* a, T_00c37664* b, void* d_) { T_00c37664* d = (T_00c37664*)d_; while (a != b) *--d = *--b; }

    GV_AI static T_00c37664* uc2(const T_00c37664* a, const T_00c37664* b, T_00c37664* d) { return ucopy((T_00c37664*)a, (T_00c37664*)b, d); }
    struct It_00c37664 {
        T_00c37664* p;
        It_00c37664() {}
        It_00c37664(T_00c37664* q) { p = q; }
    };
    GV_AI static T_00c37664* uc3(It_00c37664 a, It_00c37664 b, T_00c37664* d) { return ucopy(a.p, b.p, d); }
    GV_AI static T_00c37664* uc4(It_00c37664 a, It_00c37664 b, T_00c37664* d) { for (; a.p != b.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c37664* uc5(const T_00c37664* a, const T_00c37664* b, T_00c37664* d) { for (; a != b; ++d, ++a) construct(d, *a); return d; }
    GV_AI static T_00c37664* uc6(It_00c37664 a, It_00c37664 b, T_00c37664* d) { T_00c37664* q = d; T_00c37664* s = a.p; for (; s != b.p; ++s, ++q) construct(q, *s); return q; }
    static bool ne(const It_00c37664& a, const It_00c37664& b) { return a.p != b.p; }
    static bool en(const It_00c37664& a, const It_00c37664& b) { return b.p != a.p; }
    static bool eqq(const It_00c37664& a, const It_00c37664& b) { return b.p == a.p; }
    GV_AI static T_00c37664* u8(It_00c37664 a, It_00c37664 b, T_00c37664* d) { for (; b.p != a.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c37664* u9(It_00c37664 a, It_00c37664 b, T_00c37664* d) { for (; ne(a, b); ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c37664* u10(It_00c37664 a, It_00c37664 b, T_00c37664* d) { for (; !eqq(b, a); ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c37664* u11(It_00c37664 a, It_00c37664 b, T_00c37664* d) { if (a.p != b.p) do { construct(d, *a.p); ++a.p; ++d; } while (b.p != a.p); return d; }
    GV_AI static T_00c37664* u12(It_00c37664 a, It_00c37664 b, T_00c37664* d) { while (a.p != b.p) { construct(d, *a.p); d++; a.p++; } return d; }
    GV_AI static T_00c37664* u13(It_00c37664 a, It_00c37664 b, T_00c37664* d) { for (; a.p != b.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c37664* u14(It_00c37664 a, const It_00c37664& b, T_00c37664* d) { for (; a.p != b.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c37664* u15(It_00c37664 a, T_00c37664* b, T_00c37664* d) { for (; a.p != b; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c37664* w1(It_00c37664 a, It_00c37664 b, T_00c37664* d) { for (; a.p != b.p; a.p++, d++) construct(d, *a.p); return d; }
    GV_AI static T_00c37664* w2(It_00c37664 a, It_00c37664 b, T_00c37664* d) { for (; a.p != b.p; ++d) construct(d, *a.p++); return d; }
    static It_00c37664 pp(It_00c37664& x) { It_00c37664 t = x; ++x.p; return t; }
    GV_AI static T_00c37664* w3(It_00c37664 a, It_00c37664 b, T_00c37664* d) { for (; a.p != b.p; pp(a), ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c37664* w4(It_00c37664 a, It_00c37664 b, T_00c37664* d) { for (; a.p != b.p; ++d) { construct(d, *a.p); a = It_00c37664(a.p + 1); } return d; }
    static It_00c37664& pq(It_00c37664& x) { ++x.p; return x; }
    GV_AI static T_00c37664* w5(It_00c37664 a, It_00c37664 b, T_00c37664* d) { for (; a.p != b.p; pq(a), ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c37664* w6(It_00c37664 a, It_00c37664 b, T_00c37664* d) { for (It_00c37664 c = a; c.p != b.p; ++c.p, ++d) construct(d, *c.p); return d; }
    GV_AI static T_00c37664* w7(It_00c37664 a, It_00c37664 b, T_00c37664* d) { for (It_00c37664 c = a; c.p != b.p; pq(c), ++d) construct(d, *c.p); return d; }
    static bool nq(It_00c37664 a, It_00c37664 b) { return a.p != b.p; }
    GV_AI static T_00c37664* w8(It_00c37664 a, It_00c37664 b, T_00c37664* d) { for (; nq(a, b); ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c37664* w9(It_00c37664 a, It_00c37664 b, T_00c37664* d) { for (; nq(a, b); pq(a), ++d) construct(d, *a.p); return d; }
    static const T_00c37664& dv(It_00c37664 x) { return *x.p; }
    static const T_00c37664& dr(const It_00c37664& x) { return *x.p; }
    static T_00c37664* gp(It_00c37664 x) { return x.p; }
    static T_00c37664* gr(const It_00c37664& x) { return x.p; }
    static bool nv(It_00c37664 x, It_00c37664 y) { return x.p != y.p; }
    static bool nr(const It_00c37664& x, const It_00c37664& y) { return x.p != y.p; }
    static bool ev(It_00c37664 x, It_00c37664 y) { return x.p == y.p; }
    static bool er(const It_00c37664& x, const It_00c37664& y) { return x.p == y.p; }
    static It_00c37664& ir(It_00c37664& x) { ++x.p; return x; }
    static It_00c37664& ia(It_00c37664& x, int n) { x.p += n; return x; }
    static It_00c37664 ip(It_00c37664 x, int n) { x.p += n; return x; }
    static It_00c37664 io(It_00c37664& x) { It_00c37664 t = x; ++x.p; return t; }
    static T_00c37664* nx(T_00c37664* q) { return q + 1; }
    static T_00c37664* nx2(It_00c37664 q) { return q.p + 1; }
    GV_AI static T_00c37664* z(It_00c37664 a_, It_00c37664 b, T_00c37664* d) { It_00c37664 a = a_; for (; b.p != a.p; d = d + 1, a.p = gp(a) + 1) { construct(d, *a.p); } return d; }
    static T_00c37664* base(const It_00c37664& i) { return i.p; }
    Vec_00c37664(const Vec_00c37664& r) { if (buy(r.size())) { try { l = z(It_00c37664(r.f), It_00c37664(r.l), f); } catch (...) { tidy(); throw; } } }
    void tidy() { if (f) { destroy(f, l); deallocate(f, e - f); } f = l = e = 0; }
    void xl() const __asm__("fn_00c3298c");
    bool buy(u32 n) { f = 0; l = 0; e = 0; if (n == 0) return false; else if (max_size() < n) xl(); else { f = allocate(n); l = f; e = f + n; } return true; }
    void insert_n(It_00c37664 w, u32 n, const T_00c37664& v);
};

template <class T_00c37664> void Vec_00c37664<T_00c37664>::insert_n(It_00c37664 w, u32 n, const T_00c37664& v)
{
    T_00c37664* pw = base(w);
    T_00c37664 tmp(v);
    u32 cap = capacity();
    if (n == 0)
        ;
    else if (max_size() - size() < n)
        xlen();
    else if (cap < size() + n) {
        cap = max_size() - cap / 2 < cap ? 0 : cap + cap / 2;
        if (cap < size() + n)
            cap = size() + n;
        T_00c37664* nv = allocate(cap);
        T_00c37664* p = nv;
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
        T_00c37664* old;
        old = l;
        l = ucopy(old - n, old, l);
        copyb(base(w), old - n, old);
        fill(pw, base(w) + n, tmp);
    }
}
struct E_00c37664 { u16 a, b; };
struct Y_00c37664 { E_00c37664* a; E_00c37664* b; E_00c37664* c; E_00c37664* d; E_00c37664* e; };
struct X_00c37664 { Y_00c37664 y; Vec_00c37664<E_00c37664> v; };
extern "C" void fn_00c37664(X_00c37664* p, const X_00c37664& o) { new (p) X_00c37664(o); }
// as .fn_00c37664 00c37664
