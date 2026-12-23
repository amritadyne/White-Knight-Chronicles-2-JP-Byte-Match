// Adds to a counter kept between 0 and 99,999 through its virtual accessors.
#include "wkc2.h"

template <int N> struct vtable_gap : vtable_gap<N - 1> {
    virtual void gap(char (*)[N]);
};
template <> struct vtable_gap<0> {};



struct counter_0038ca1c : vtable_gap<119> {
    virtual void set(u32 value, int id);
    virtual int get(int id);
};

extern "C" u32 fn_0038ca1c(counter_0038ca1c* s, int amount, int id) {
    int n = s->get(id) + amount;
    if (n > 99999) n = 99999;
    n = n < 0 ? 0 : n;
    s->set(n, id);
    return n;
}

struct counter_0038cc1c : vtable_gap<122> {
    virtual void set(u32 value, int id);
    virtual int get(int id);
};

extern "C" u32 fn_0038cc1c(counter_0038cc1c* s, int amount, int id) {
    int n = s->get(id) + amount;
    if (n > 99999) n = 99999;
    n = n < 0 ? 0 : n;
    s->set(n, id);
    return n;
}

struct counter_00397cf8 : vtable_gap<119> {
    virtual void set(u32 value, int id);
    virtual int get(int id);
};

extern "C" u32 fn_00397cf8(counter_00397cf8* s, int amount, int id) {
    int n = s->get(id) + amount;
    if (n > 99999) n = 99999;
    n = n < 0 ? 0 : n;
    s->set(n, id);
    return n;
}

struct counter_00397de0 : vtable_gap<122> {
    virtual void set(u32 value, int id);
    virtual int get(int id);
};

extern "C" u32 fn_00397de0(counter_00397de0* s, int amount, int id) {
    int n = s->get(id) + amount;
    if (n > 99999) n = 99999;
    n = n < 0 ? 0 : n;
    s->set(n, id);
    return n;
}

struct counter_0039c9fc : vtable_gap<119> {
    virtual void set(u32 value, int id);
    virtual int get(int id);
};

extern "C" u32 fn_0039c9fc(counter_0039c9fc* s, int amount, int id) {
    int n = s->get(id) + amount;
    if (n > 99999) n = 99999;
    n = n < 0 ? 0 : n;
    s->set(n, id);
    return n;
}

struct counter_0039cae4 : vtable_gap<122> {
    virtual void set(u32 value, int id);
    virtual int get(int id);
};

extern "C" u32 fn_0039cae4(counter_0039cae4* s, int amount, int id) {
    int n = s->get(id) + amount;
    if (n > 99999) n = 99999;
    n = n < 0 ? 0 : n;
    s->set(n, id);
    return n;
}

