// Shows the one of three menu messages that applies.
#include "wkc2.h"

struct message_menu {
    char pad_0[404];
    u32 f_194;
};

extern "C" {

void fn_0004dfc8(void*, u32, int, int, int);

static __attribute__((noinline)) int stub_00744cd0(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static __attribute__((noinline)) int stub_0074bf20(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static __attribute__((noinline)) int stub_00755f88(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static __attribute__((noinline)) int stub_0076abb8(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static __attribute__((noinline)) int stub_0076e0e0(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static __attribute__((noinline)) int stub_00774824(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static __attribute__((noinline)) int stub_007812d4(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static __attribute__((noinline)) int stub_0078a298(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static __attribute__((noinline)) int stub_0079aa9c(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static __attribute__((noinline)) int stub_007a1ad0(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static __attribute__((noinline)) int stub_007aa738(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct state_0074654c {
    char pad_0[122];
    u16 count;
};

void fn_0074654c(state_0074654c* s, message_menu* m) {
    u32 v = m->f_194;
    fn_0004dfc8(m, v, 897, 1, 0);
    fn_0004dfc8(m, v, 898, 1, 0);
    fn_0004dfc8(m, v, 901, 1, 0);
    if ((u8)stub_00744cd0(s)) {
        if (s->count == 3) {
            fn_0004dfc8(m, v, 898, 1, 1);
        } else {
            fn_0004dfc8(m, v, 901, 1, 1);
        }
    } else {
        fn_0004dfc8(m, v, 897, 1, 1);
    }
}

struct state_0074dbe0 {
    char pad_0[382];
    u16 count;
};

void fn_0074dbe0(state_0074dbe0* s, message_menu* m) {
    u32 v = m->f_194;
    fn_0004dfc8(m, v, 865, 1, 0);
    fn_0004dfc8(m, v, 866, 1, 0);
    fn_0004dfc8(m, v, 867, 1, 0);
    if ((u8)stub_0074bf20(s)) {
        if (s->count == 1) {
            fn_0004dfc8(m, v, 866, 1, 1);
        } else {
            fn_0004dfc8(m, v, 867, 1, 1);
        }
    } else {
        fn_0004dfc8(m, v, 865, 1, 1);
    }
}

struct state_00757be0 {
    char pad_0[46];
    u16 count;
};

void fn_00757be0(state_00757be0* s, message_menu* m) {
    u32 v = m->f_194;
    fn_0004dfc8(m, v, 1481, 1, 0);
    fn_0004dfc8(m, v, 1482, 1, 0);
    fn_0004dfc8(m, v, 1483, 1, 0);
    if ((u8)stub_00755f88(s)) {
        if (s->count == 3) {
            fn_0004dfc8(m, v, 1482, 1, 1);
        } else {
            fn_0004dfc8(m, v, 1483, 1, 1);
        }
    } else {
        fn_0004dfc8(m, v, 1481, 1, 1);
    }
}

struct state_0076bc1c {
    char pad_0[202];
    u16 count;
};

void fn_0076bc1c(state_0076bc1c* s, message_menu* m) {
    u32 v = m->f_194;
    fn_0004dfc8(m, v, 1543, 1, 0);
    fn_0004dfc8(m, v, 1544, 1, 0);
    fn_0004dfc8(m, v, 1545, 1, 0);
    if ((u8)stub_0076abb8(s)) {
        if (s->count == 3) {
            fn_0004dfc8(m, v, 1544, 1, 1);
        } else {
            fn_0004dfc8(m, v, 1545, 1, 1);
        }
    } else {
        fn_0004dfc8(m, v, 1543, 1, 1);
    }
}

struct state_0076f414 {
    char pad_0[194];
    u16 count;
};

void fn_0076f414(state_0076f414* s, message_menu* m) {
    u32 v = m->f_194;
    fn_0004dfc8(m, v, 1543, 1, 0);
    fn_0004dfc8(m, v, 1544, 1, 0);
    fn_0004dfc8(m, v, 1545, 1, 0);
    if ((u8)stub_0076e0e0(s)) {
        if (s->count == 3) {
            fn_0004dfc8(m, v, 1544, 1, 1);
        } else {
            fn_0004dfc8(m, v, 1545, 1, 1);
        }
    } else {
        fn_0004dfc8(m, v, 1543, 1, 1);
    }
}

struct state_00777b3c {
    char pad_0[274];
    u16 count;
};

void fn_00777b3c(state_00777b3c* s, message_menu* m) {
    u32 v = m->f_194;
    fn_0004dfc8(m, v, 1835, 1, 0);
    fn_0004dfc8(m, v, 1836, 1, 0);
    fn_0004dfc8(m, v, 1837, 1, 0);
    if ((u8)stub_00774824(s)) {
        if (s->count == 2) {
            fn_0004dfc8(m, v, 1836, 1, 1);
        } else {
            fn_0004dfc8(m, v, 1837, 1, 1);
        }
    } else {
        fn_0004dfc8(m, v, 1835, 1, 1);
    }
}

struct state_007830d4 {
    char pad_0[686];
    u16 count;
};

void fn_007830d4(state_007830d4* s, message_menu* m) {
    u32 v = m->f_194;
    fn_0004dfc8(m, v, 1897, 1, 0);
    fn_0004dfc8(m, v, 1898, 1, 0);
    fn_0004dfc8(m, v, 1899, 1, 0);
    if ((u8)stub_007812d4(s)) {
        if (s->count == 1) {
            fn_0004dfc8(m, v, 1898, 1, 1);
        } else {
            fn_0004dfc8(m, v, 1899, 1, 1);
        }
    } else {
        fn_0004dfc8(m, v, 1897, 1, 1);
    }
}

struct state_0078b410 {
    char pad_0[46];
    u16 count;
};

void fn_0078b410(state_0078b410* s, message_menu* m) {
    u32 v = m->f_194;
    fn_0004dfc8(m, v, 1931, 1, 0);
    fn_0004dfc8(m, v, 1932, 1, 0);
    fn_0004dfc8(m, v, 1933, 1, 0);
    if ((u8)stub_0078a298(s)) {
        if (s->count == 2) {
            fn_0004dfc8(m, v, 1932, 1, 1);
        } else {
            fn_0004dfc8(m, v, 1933, 1, 1);
        }
    } else {
        fn_0004dfc8(m, v, 1931, 1, 1);
    }
}

struct state_0079c334 {
    char pad_0[122];
    u16 count;
};

void fn_0079c334(state_0079c334* s, message_menu* m) {
    u32 v = m->f_194;
    fn_0004dfc8(m, v, 2567, 1, 0);
    fn_0004dfc8(m, v, 2568, 1, 0);
    fn_0004dfc8(m, v, 2569, 1, 0);
    if ((u8)stub_0079aa9c(s)) {
        if (s->count == 2) {
            fn_0004dfc8(m, v, 2568, 1, 1);
        } else {
            fn_0004dfc8(m, v, 2569, 1, 1);
        }
    } else {
        fn_0004dfc8(m, v, 2567, 1, 1);
    }
}

struct state_007a5078 {
    char pad_0[694];
    u16 count;
};

void fn_007a5078(state_007a5078* s, message_menu* m) {
    u32 v = m->f_194;
    fn_0004dfc8(m, v, 1897, 1, 0);
    fn_0004dfc8(m, v, 1898, 1, 0);
    fn_0004dfc8(m, v, 1899, 1, 0);
    if ((u8)stub_007a1ad0(s)) {
        if (s->count == 1) {
            fn_0004dfc8(m, v, 1898, 1, 1);
        } else {
            fn_0004dfc8(m, v, 1899, 1, 1);
        }
    } else {
        fn_0004dfc8(m, v, 1897, 1, 1);
    }
}

struct state_007ac6bc {
    char pad_0[50];
    u16 count;
};

void fn_007ac6bc(state_007ac6bc* s, message_menu* m) {
    u32 v = m->f_194;
    fn_0004dfc8(m, v, 1931, 1, 0);
    fn_0004dfc8(m, v, 1932, 1, 0);
    fn_0004dfc8(m, v, 1933, 1, 0);
    if ((u8)stub_007aa738(s)) {
        if (s->count == 2) {
            fn_0004dfc8(m, v, 1932, 1, 1);
        } else {
            fn_0004dfc8(m, v, 1933, 1, 1);
        }
    } else {
        fn_0004dfc8(m, v, 1931, 1, 1);
    }
}

}
