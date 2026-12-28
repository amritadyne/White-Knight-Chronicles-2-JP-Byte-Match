// flags: -O2
#ifndef WKC2_GVECTOR_H
#define WKC2_GVECTOR_H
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
    static void construct(T* p, const T& v) { construct1(p, v); }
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

    struct It {
        union { u32 u; T* p; };
        It() {}
        It(T* q) { p = q; }
    };
    static T* base(const It& i) { return i.p; }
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
#endif

struct pr16 { u16 a[2]; };
template <class T> struct AVec {
    int al;
    T *f, *l, *e;
    static T* allocate(u32 n) { return (T*)fn_00bc3620(n * sizeof(T), __alignof__(T)); }
    static void deallocate(T* p, u32) { ::operator delete(p); }
    static void destroy1(const T* p) { p->~T(); }
    static void destroy(T* a, T* b) { for (; a != b; ++a) destroy1(a); }
    static T* ucopy_(T* a, T* b, T* d, const void* al) __asm__("fn_00c2ed44");
    T* ucopy(T* a, T* b, T* d) { return ucopy_(a, b, d, this); }
    void xlen() const { throw std::length_error("vector<T> too long"); }
    u32 size() const { return f == 0 ? 0 : l - f; }
    u32 capacity() const { return f == 0 ? 0 : e - f; }
    u32 max_size() const { u32 n = (u32)-1 / sizeof(T); return 0 < n ? n : 1; }
    static T* copy(T* a, T* b, T* d) { for (; a != b; ++d, ++a) *d = *a; return d; }
    void clear() { T* a = f; T* b = l; if (a != b) { destroy(a, b); l = a; } }
    bool buy(u32 n)
    {
        f = 0; l = 0; e = 0;
        if (n == 0) return false;
        if (max_size() < n) xlen();
        f = allocate(n); l = f; e = f + n;
        return true;
    }
    AVec& operator=(const AVec& r)
    {
        if (this != &r) {
            if (r.size() == 0)
                clear();
            else if (r.size() <= size()) {
                T* p = copy(r.f, r.l, f);
                destroy(p, l);
                l = f + r.size();
            } else if (r.size() <= capacity()) {
                T* p = r.f + size();
                copy(r.f, p, f);
                l = ucopy(p, r.l, l);
            } else {
                if (f != 0) { destroy(f, l); deallocate(f, e - f); }
                if (buy(r.size()))
                    l = ucopy(r.f, r.l, f);
            }
        }
        return *this;
    }
};
struct rec { u8 b[12]; AVec<pr16> v; };
extern "C" rec* fn_00c39560(rec* a, rec* b, rec* d) { for (; a != b; ++d, ++a) *d = *a; return d; }
