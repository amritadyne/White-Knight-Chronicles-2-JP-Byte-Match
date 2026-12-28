// flags: -O2
#define GS_TIDY_CALL
#include "wkc2_gstring.h"

// std::vector<std::string>::push_back, called with a C string.
#define GV_AI __attribute__((always_inline))
void operator delete(void* p, void* q) throw() __asm__("fn_00bc39d0");
inline void* operator new(sz, void* p) throw() { return p; }

template <class T> struct Vec {
    int al;
    T *f, *l, *e;

    static void construct(T* p, const T& v) { new (p) T(v); }
    static void destroy1(T* p) { T::T::tidy(p, true, 0); }
    u32 size() const { return f == 0 ? 0 : l - f; }
    u32 capacity() const { return f == 0 ? 0 : e - f; }
    GV_AI static void ufilln(T* a, u32 n, const T& v)
    {
        T* nx = a;
        try {
            for (; 0 < n; --n, ++a)
                construct(a, v);
        } catch (...) {
            for (; nx != a; ++nx)
                destroy1(nx);
            throw;
        }
    }
    GV_AI static T* ufill(T* p, u32 n, const T& v) { ufilln(p, n, v); return p + n; }

    struct Cit {
        T* p;
        Cit() {}
        Cit(T* q) { p = q; }
        Cit& operator+=(int n) { p += n; return *this; }
        int operator-(const Cit& r) const { return p - r.p; }
    };
    struct It : Cit {
        It() {}
        It(T* q) : Cit(q) {}
        It& operator+=(int n) { (*(Cit*)this) += n; return *this; }
        It operator+(int n) const { It t = *this; return t += n; }
        int operator-(const Cit& r) const { return (*(Cit*)this) - r; }
    };
    GV_AI It begin() { return It(f); }
    It end() { return It(l); }
    void insert_n(It w, u32 n, const T& v) __asm__("fn_00c38a88");
    GV_AI It insert(It w, const T& v)
    {
        u32 o = size() == 0 ? 0 : w - begin();
        insert_n(w, 1, v);
        return begin() + o;
    }
    void push_back(const T& v)
    {
        if (size() < capacity())
            l = ufill(l, 1, v);
        else
            insert(end(), v);
    }
};

struct Own {
    int a[5];
    Vec<Ss> v;
};
extern "C" void fn_00c393c0(Own* o, const char* q) { o->v.push_back(Ss(q)); }
