// Calls the general virtual function with a record's id, or 0 without one.
#include "wkc2.h"

template <int N> struct vtable_gap : vtable_gap<N - 1> {
    virtual void gap(char (*)[N]);
};
template <> struct vtable_gap<0> {};



struct handler_0038e420 : vtable_gap<160> {
    virtual void handle(int on, int id, void* a, void* b);
};

extern "C" void fn_0038e420(handler_0038e420* s, u16* id, void* a, void* b) {
    if (!id) {
        s->handle(1, 0, a, b);
    } else {
        s->handle(1, *id, a, b);
    }
}

struct handler_0038f36c : vtable_gap<182> {
    virtual void handle(int on, int id, void* a, void* b);
};

extern "C" void fn_0038f36c(handler_0038f36c* s, u16* id, void* a, void* b) {
    if (!id) {
        s->handle(1, 0, a, b);
    } else {
        s->handle(1, *id, a, b);
    }
}

struct handler_0038f600 : vtable_gap<188> {
    virtual void handle(int on, int id, void* a, void* b);
};

extern "C" void fn_0038f600(handler_0038f600* s, u16* id, void* a, void* b) {
    if (!id) {
        s->handle(1, 0, a, b);
    } else {
        s->handle(1, *id, a, b);
    }
}

struct handler_0038f99c : vtable_gap<194> {
    virtual void handle(int on, int id, void* a, void* b);
};

extern "C" void fn_0038f99c(handler_0038f99c* s, u16* id, void* a, void* b) {
    if (!id) {
        s->handle(1, 0, a, b);
    } else {
        s->handle(1, *id, a, b);
    }
}

struct handler_00398f78 : vtable_gap<160> {
    virtual void handle(int on, int id, void* a, void* b);
};

extern "C" void fn_00398f78(handler_00398f78* s, u16* id, void* a, void* b) {
    if (!id) {
        s->handle(1, 0, a, b);
    } else {
        s->handle(1, *id, a, b);
    }
}

struct handler_00399304 : vtable_gap<182> {
    virtual void handle(int on, int id, void* a, void* b);
};

extern "C" void fn_00399304(handler_00399304* s, u16* id, void* a, void* b) {
    if (!id) {
        s->handle(1, 0, a, b);
    } else {
        s->handle(1, *id, a, b);
    }
}

struct handler_00399478 : vtable_gap<188> {
    virtual void handle(int on, int id, void* a, void* b);
};

extern "C" void fn_00399478(handler_00399478* s, u16* id, void* a, void* b) {
    if (!id) {
        s->handle(1, 0, a, b);
    } else {
        s->handle(1, *id, a, b);
    }
}

struct handler_003995ec : vtable_gap<194> {
    virtual void handle(int on, int id, void* a, void* b);
};

extern "C" void fn_003995ec(handler_003995ec* s, u16* id, void* a, void* b) {
    if (!id) {
        s->handle(1, 0, a, b);
    } else {
        s->handle(1, *id, a, b);
    }
}

struct handler_0039d774 : vtable_gap<160> {
    virtual void handle(int on, int id, void* a, void* b);
};

extern "C" void fn_0039d774(handler_0039d774* s, u16* id, void* a, void* b) {
    if (!id) {
        s->handle(1, 0, a, b);
    } else {
        s->handle(1, *id, a, b);
    }
}

