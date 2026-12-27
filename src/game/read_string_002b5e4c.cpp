#include "wkc2.h"

// The game's std::string (Dinkumware) assigned from a script string.
struct Value { int type, value; };
extern "C" {
char* fn_00041bd0(Value*);
typedef __SIZE_TYPE__ sz;
sz strlen(const char*) __asm__("fn_00bc2f00");
void* memcpy(void*, const void*, sz) __asm__("fn_00bc2ee0");
void* memmove(void*, const void*, sz) __asm__("fn_00bc2ef0");
}
struct Str_ {
    int al;
    union { char b[16]; char* p; } u;
    u32 m_n, m_r;
    static void as(char& a, const char& b) { a = b; }
    char* my() { return 16 <= m_r ? u.p : u.b; }
    const char* my() const { return 16 <= m_r ? u.p : u.b; }
    u32 size() const { return m_n; }
    void eos(u32 n) { as(my()[m_n = n], char()); }
    bool inside(const char* q) { if (q < my() || my() + m_n <= q) return false; else return true; }
    bool grow(u32 n, bool trim = false) __asm__("fn_00bdf238");
    void xran() const __asm__("fn_01056604");
    Str_& erase(u32 off = 0, u32 n = (u32)-1) {
        if (m_n < off) xran();
        if (m_n - off < n) n = m_n - off;
        if (0 < n) {
            memmove(my() + off, my() + off + n, m_n - off - n);
            u32 s = m_n - n;
            eos(s);
        }
        return *this;
    }
    Str_& assign(const Str_& s, u32 o, u32 n) {
        if (s.size() < o) xran();
        u32 k = s.size() - o;
        if (n < k) k = n;
        if (this == &s) erase((u32)(o + k)), erase(0, o);
        else if (grow(k)) { memcpy(my(), s.my() + o, k); eos(k); }
        return *this;
    }
    Str_& assign(const char* q, u32 n) {
        if (inside(q)) return assign(*this, q - my(), n);
        if (grow(n)) { memcpy(my(), q, n); eos(n); }
        return *this;
    }
    Str_& assign(const char* q) { return assign(q, strlen(q)); }
};

template <int N> struct Obj { char p[N]; Str_ s; };
template <int N> struct T_ { Obj<N>* o; };

extern "C" int fn_002b5e4c(Value* a, int n, T_<112>* t) {
    t->o->s.assign(fn_00041bd0(a));
    return 0;
}

extern "C" int fn_002b60e4(Value* a, int n, T_<84>* t) {
    t->o->s.assign(fn_00041bd0(a));
    return 0;
}

extern "C" int fn_002b681c(Value* a, int n, T_<56>* t) {
    t->o->s.assign(fn_00041bd0(a));
    return 0;
}

extern "C" int fn_002b6ab4(Value* a, int n, T_<28>* t) {
    t->o->s.assign(fn_00041bd0(a));
    return 0;
}

extern "C" int fn_002b6d4c(Value* a, int n, T_<320>* t) {
    t->o->s.assign(fn_00041bd0(a));
    return 0;
}

extern "C" int fn_002b6fe4(Value* a, int n, T_<140>* t) {
    t->o->s.assign(fn_00041bd0(a));
    return 0;
}

extern "C" int fn_002b727c(Value* a, int n, T_<348>* t) {
    t->o->s.assign(fn_00041bd0(a));
    return 0;
}
