// Near miss of 00b0055c: two registers exchanged for slot and offset (also 00b009a8)
// Not matching yet: two registers exchanged (r8 and r10 for the slot and its offset), scores 49 and 88.
#include "wkc2.h"
union Q { u16 w; struct { u8 a, b; }; };// The values of a set of render states: each state gets its slot the first
#include "wkc2.h"

struct state_entry {
    u16 id;
    u16 offset;
};

struct blend_equations {
    u8 alpha;
    u8 color;
};

struct blend_factors {
    u8 v[4];
};

extern "C" u16 g_state_offsets[];

struct state_set {
    union {
        u8 bytes[136];
        struct {
            char pad_0[28];
            state_entry entries[16];
            u16 slots[20];
            u32 count;
        };
    };

    u16 slot(int id) {
        u16& s = slots[id];
        u16 i = s;
        if (i <= 15) return i;
        u32 k = count;
        count = k + 1;
        entries[k].offset = g_state_offsets[id];
        entries[k].id = id;
        s = k;
        return k;
    }

    void* value(int id) { return bytes + entries[slot(id)].offset; }
    template <class T> void set(int id, const T& v) { *(T*)value(id) = v; }
    template <class T> void put(int id, T v) { *(T*)value(id) = v; }
};

static inline int blend_equation(int mode) {
    switch (mode) {
    case 0x8006: return 0;
    case 0x8007: return 1;
    case 0x8008: return 2;
    case 0x800a: return 3;
    case 0x800b: return 4;
    }
    return 0;
}

static inline int blend_factor(int factor) {
    switch (factor) {
    case 0: return 0;
    case 1: return 1;
    case 0x300: return 2;
    case 0x301: return 3;
    case 0x302: return 4;
    case 0x303: return 5;
    case 0x304: return 6;
    case 0x305: return 7;
    case 0x306: return 8;
    case 0x307: return 9;
    case 0x308: return 10;
    case 0x8001: return 11;
    case 0x8002: return 12;
    case 0x8003: return 13;
    case 0x8004: return 14;
    }
    return 0;
}

extern "C" void fn_00b0055c(state_set* s, int color, int alpha) { Q x; x.b = blend_equation(alpha); x.a = blend_equation(color); s->set(15, x.w); }
union Q4 { u32 w; struct { u8 a, b, c, d; }; };// The values of a set of render states: each state gets its slot the first
extern "C" void fn_00b009a8(state_set* s, int a, int b, int c, int d) { Q4 x; x.a = blend_factor(a); x.b = blend_factor(b); x.c = blend_factor(c); x.d = blend_factor(d); s->set(14, x.w); }
