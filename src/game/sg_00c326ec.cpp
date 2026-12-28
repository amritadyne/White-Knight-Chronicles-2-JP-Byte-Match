// Copy-constructs a record that ends in a std::vector of 4-byte elements.
/* The game's std::vector (Dinkumware layout: allocator, first, last, end) for
   elements without a destructor, as the code at 0xc2f000-0xc3a000 uses it
   ("// flags: -O2"). The iterator holds a union, which keeps GCC from
   splitting it into scalars: its value is copied once, at function entry.
   GV_COPY_CALL: the string_00c326ec's copy constructor is a call (fn_00c2fbd0). */
#include "wkc2.h"
#define GV_AI __attribute__((always_inline))
typedef __SIZE_TYPE__ gv_size;
extern "C" void* fn_00bc3620(gv_size size, gv_size align);
void operator delete(void* p) throw() __asm__("fn_01056574");
void operator delete(void* p, void* q) throw() __asm__("fn_00bc39d0");
inline void* operator new(gv_size, void* p) throw() { return p; }

namespace std {
struct exception_00c326ec {
    exception_00c326ec() throw() {}
    virtual ~exception_00c326ec() throw();
    virtual const char* what() const throw();
};
struct string_00c326ec {
    int _Alval;
    union { char _Buf[16]; char* _Ptr; } _Bx;
    u32 _Mysize;
    u32 _Myres;
    string_00c326ec(const char* s) __asm__("fn_00c226e0");
#ifdef GV_COPY_CALL
    string_00c326ec(const string_00c326ec& r) __asm__("fn_00c2fbd0");
#else
    string_00c326ec(const string_00c326ec& r) { _Tidy(); assign(r, 0, (u32)-1); }
#endif
    ~string_00c326ec() { _Tidy(true); }
    void _Tidy(bool built = false, u32 n = 0) throw() __asm__("fn_00c2eef4");
    string_00c326ec& assign(const string_00c326ec& r, u32 pos, u32 n) __asm__("fn_00bd78d8");
};
struct logic_error_00c326ec : exception_00c326ec {
    string_00c326ec _Str;
    explicit logic_error_00c326ec(const string_00c326ec& m) : _Str(m) {}
    virtual ~logic_error_00c326ec() throw();
    virtual const char* what() const throw();
};
struct length_error_00c326ec : logic_error_00c326ec {
    explicit length_error_00c326ec(const string_00c326ec& m) : logic_error_00c326ec(m) {}
    virtual ~length_error_00c326ec() throw();
};
}

template <class T_00c326ec> struct Vec_00c326ec {
    int al;
    T_00c326ec *f, *l, *e;

    static T_00c326ec* allocate(u32 n) { return (T_00c326ec*)fn_00bc3620(n * sizeof(T_00c326ec), __alignof__(T_00c326ec)); }
    static void deallocate(T_00c326ec* p, u32) { ::operator delete(p); }
    GV_AI static void construct1(T_00c326ec* p, const T_00c326ec& v) { new (p) T_00c326ec(v); }
    static void construct(T_00c326ec* p, const T_00c326ec& v) { construct1(p, v); }
    static void destroy1(const T_00c326ec* p) { p->~T_00c326ec(); }
    GV_AI static void destroyr(T_00c326ec* a, T_00c326ec* b) { for (; a != b; ++a) destroy1(a); }
    GV_AI static void destroy(T_00c326ec* a, T_00c326ec* b) { destroyr(a, b); }
    void xlen() const { throw std::length_error_00c326ec("vector<T_00c326ec> too long"); }
    u32 size() const { return f == 0 ? 0 : l - f; }
    u32 capacity() const { return f == 0 ? 0 : e - f; }
    u32 max_size() const { u32 n = (u32)-1 / sizeof(T_00c326ec); return 0 < n ? n : 1; }

    GV_AI static T_00c326ec* ucopy(T_00c326ec* a, T_00c326ec* b, T_00c326ec* d)
    {
        T_00c326ec* nx = d;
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
    GV_AI static void ufilln(T_00c326ec* a, u32 n, const T_00c326ec& v)
    {
        T_00c326ec* nx = a;
        try {
            for (; 0 < n; --n, ++a)
                construct(a, v);
        } catch (...) {
            destroy(nx, a);
            throw;
        }
    }
    GV_AI static T_00c326ec* ufill(T_00c326ec* p, const u32 n, const T_00c326ec& v) { ufilln(p, n, v); T_00c326ec* r = p + n; return r; }
    GV_AI static void fill(T_00c326ec* a, T_00c326ec* b, const T_00c326ec& v) { T_00c326ec* q = a; for (; q != b; ++q) *q = v; }
    GV_AI static void copyb(T_00c326ec* a, T_00c326ec* b, void* d_) { T_00c326ec* d = (T_00c326ec*)d_; while (a != b) *--d = *--b; }

    GV_AI static T_00c326ec* uc2(const T_00c326ec* a, const T_00c326ec* b, T_00c326ec* d) { return ucopy((T_00c326ec*)a, (T_00c326ec*)b, d); }
    struct It_00c326ec {
        T_00c326ec* p;
        It_00c326ec() {}
        It_00c326ec(T_00c326ec* q) { p = q; }
    };
    GV_AI static T_00c326ec* uc3(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { return ucopy(a.p, b.p, d); }
    GV_AI static T_00c326ec* uc4(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { for (; a.p != b.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c326ec* uc5(const T_00c326ec* a, const T_00c326ec* b, T_00c326ec* d) { for (; a != b; ++d, ++a) construct(d, *a); return d; }
    GV_AI static T_00c326ec* uc6(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { T_00c326ec* q = d; T_00c326ec* s = a.p; for (; s != b.p; ++s, ++q) construct(q, *s); return q; }
    static bool ne(const It_00c326ec& a, const It_00c326ec& b) { return a.p != b.p; }
    static bool en(const It_00c326ec& a, const It_00c326ec& b) { return b.p != a.p; }
    static bool eqq(const It_00c326ec& a, const It_00c326ec& b) { return b.p == a.p; }
    GV_AI static T_00c326ec* u8(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { for (; b.p != a.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c326ec* u9(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { for (; ne(a, b); ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c326ec* u10(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { for (; !eqq(b, a); ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c326ec* u11(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { if (a.p != b.p) do { construct(d, *a.p); ++a.p; ++d; } while (b.p != a.p); return d; }
    GV_AI static T_00c326ec* u12(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { while (a.p != b.p) { construct(d, *a.p); d++; a.p++; } return d; }
    GV_AI static T_00c326ec* u13(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { for (; a.p != b.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c326ec* u14(It_00c326ec a, const It_00c326ec& b, T_00c326ec* d) { for (; a.p != b.p; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c326ec* u15(It_00c326ec a, T_00c326ec* b, T_00c326ec* d) { for (; a.p != b; ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c326ec* w1(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { for (; a.p != b.p; a.p++, d++) construct(d, *a.p); return d; }
    GV_AI static T_00c326ec* w2(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { for (; a.p != b.p; ++d) construct(d, *a.p++); return d; }
    static It_00c326ec pp(It_00c326ec& x) { It_00c326ec t = x; ++x.p; return t; }
    GV_AI static T_00c326ec* w3(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { for (; a.p != b.p; pp(a), ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c326ec* w4(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { for (; a.p != b.p; ++d) { construct(d, *a.p); a = It_00c326ec(a.p + 1); } return d; }
    static It_00c326ec& pq(It_00c326ec& x) { ++x.p; return x; }
    GV_AI static T_00c326ec* w5(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { for (; a.p != b.p; pq(a), ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c326ec* w6(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { for (It_00c326ec c = a; c.p != b.p; ++c.p, ++d) construct(d, *c.p); return d; }
    GV_AI static T_00c326ec* w7(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { for (It_00c326ec c = a; c.p != b.p; pq(c), ++d) construct(d, *c.p); return d; }
    static bool nq(It_00c326ec a, It_00c326ec b) { return a.p != b.p; }
    GV_AI static T_00c326ec* w8(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { for (; nq(a, b); ++a.p, ++d) construct(d, *a.p); return d; }
    GV_AI static T_00c326ec* w9(It_00c326ec a, It_00c326ec b, T_00c326ec* d) { for (; nq(a, b); pq(a), ++d) construct(d, *a.p); return d; }
    static const T_00c326ec& dv(It_00c326ec x) { return *x.p; }
    static const T_00c326ec& dr(const It_00c326ec& x) { return *x.p; }
    static T_00c326ec* gp(It_00c326ec x) { return x.p; }
    static T_00c326ec* gr(const It_00c326ec& x) { return x.p; }
    static bool nv(It_00c326ec x, It_00c326ec y) { return x.p != y.p; }
    static bool nr(const It_00c326ec& x, const It_00c326ec& y) { return x.p != y.p; }
    static bool ev(It_00c326ec x, It_00c326ec y) { return x.p == y.p; }
    static bool er(const It_00c326ec& x, const It_00c326ec& y) { return x.p == y.p; }
    static It_00c326ec& ir(It_00c326ec& x) { ++x.p; return x; }
    static It_00c326ec& ia(It_00c326ec& x, int n) { x.p += n; return x; }
    static It_00c326ec ip(It_00c326ec x, int n) { x.p += n; return x; }
    static It_00c326ec io(It_00c326ec& x) { It_00c326ec t = x; ++x.p; return t; }
    static T_00c326ec* nx(T_00c326ec* q) { return q + 1; }
    static T_00c326ec* nx2(It_00c326ec q) { return q.p + 1; }
    GV_AI static T_00c326ec* z(It_00c326ec a_, It_00c326ec b, T_00c326ec* d) { It_00c326ec a = a_; for (; b.p != a.p; d = d + 1, a.p = gp(a) + 1) { construct(d, *a.p); } return d; }
    static T_00c326ec* base(const It_00c326ec& i) { return i.p; }
    Vec_00c326ec(const Vec_00c326ec& r) { if (buy(r.size())) { try { l = z(It_00c326ec(r.f), It_00c326ec(r.l), f); } catch (...) { tidy(); throw; } } }
    void tidy() { if (f) { destroy(f, l); deallocate(f, e - f); } f = l = e = 0; }
    void xl() const __asm__("fn_00c325ec");
    bool buy(u32 n) { f = 0; l = 0; e = 0; if (n == 0) return false; else if (max_size() < n) xl(); else { f = allocate(n); l = f; e = f + n; } return true; }
    void insert_n(It_00c326ec w, u32 n, const T_00c326ec& v);
};

template <class T_00c326ec> void Vec_00c326ec<T_00c326ec>::insert_n(It_00c326ec w, u32 n, const T_00c326ec& v)
{
    T_00c326ec* pw = base(w);
    T_00c326ec tmp(v);
    u32 cap = capacity();
    if (n == 0)
        ;
    else if (max_size() - size() < n)
        xlen();
    else if (cap < size() + n) {
        cap = max_size() - cap / 2 < cap ? 0 : cap + cap / 2;
        if (cap < size() + n)
            cap = size() + n;
        T_00c326ec* nv = allocate(cap);
        T_00c326ec* p = nv;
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
        T_00c326ec* old;
        old = l;
        l = ucopy(old - n, old, l);
        copyb(base(w), old - n, old);
        fill(pw, base(w) + n, tmp);
    }
}
struct E_00c326ec { u16 a, b; };
struct Y_00c326ec { u8 a, b; E_00c326ec* c; E_00c326ec* d; };
struct X_00c326ec { Y_00c326ec y; Vec_00c326ec<E_00c326ec> v; };
extern "C" void fn_00c326ec(X_00c326ec* p, const X_00c326ec& o) { new (p) X_00c326ec(o); }
// as .fn_00c326ec 00c326ec
