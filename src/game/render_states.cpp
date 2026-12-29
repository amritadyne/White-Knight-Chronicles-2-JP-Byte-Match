// The values of a set of render states: each state gets its slot the first
// time it is set.
#include "wkc2.h"

struct state_entry {
    u16 id;
    u16 offset;
};

union byte_pair {
    u16 value;
    struct {
        u8 high;
        u8 low;
    };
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
};

extern "C" {

int fn_00aff598(state_set* s, int id) {
    return s->slot(id);
}

void fn_00aff600(state_set* s, int id, const u8* v) {
    *(u8*)s->value(id) = *v;
}

void fn_00aff694(state_set* s, int id, const u16* v) {
    *(u16*)s->value(id) = *v;
}

void fn_00aff728(state_set* s, int id, const u32* v) {
    *(u32*)s->value(id) = *v;
}

void fn_00affe50(state_set* s, u8 v) {
    *(u8*)s->value(11) = v & 1;
}

void fn_00affed0(state_set* s, u8 v) {
    *(u8*)s->value(9) = v & 1;
}

void fn_00afff50(state_set* s, u8 v) {
    *(u8*)s->value(8) = v & 15;
}

void fn_00b00078(state_set* s, u8 v) {
    *(u8*)s->value(3) = v & 15;
}

void fn_00b000f8(state_set* s, u8 v) {
    *(u8*)s->value(10) = v;
}

void fn_00b00174(state_set* s, u8 v) {
    *(u8*)s->value(7) = v;
}

void fn_00b001f0(state_set* s, u8 v) {
    *(u8*)s->value(6) = v;
}

void fn_00b0026c(state_set* s, u8 v) {
    *(u8*)s->value(4) = v;
}

void fn_00b002e8(state_set* s, u8 v) {
    *(u8*)s->value(2) = v;
}

void fn_00b00364(state_set* s, u8 v) {
    *(u8*)s->value(1) = v;
}

void fn_00b006a8(state_set* s, int a, int b) {
    byte_pair x;
    x.high = a & 15;
    x.low = b;
    s->set(12, x.value);
}

void fn_00b00738(state_set* s, float v) {
    s->set<u16>(18, (int)(v * 256.0f));
}

void fn_00b00dd4(state_set* s, u32 v) {
    *(u32*)s->value(16) = v;
}

}
