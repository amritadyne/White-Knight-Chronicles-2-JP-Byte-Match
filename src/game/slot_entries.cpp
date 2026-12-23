// The entry of a slot, from the long or the short table.
#include "wkc2.h"

template <int N> struct slot_vtable : slot_vtable<N - 1> {
    virtual void unknown(char (*)[N]);
};

template <> struct slot_vtable<0> {
};

struct slot_pair {
    u16 v[2];
};

extern "C" {


struct slot_table_0038f2dc {
    slot_pair other[1];
    slot_pair v[4];
};

struct slot_owner_0038f2dc : slot_vtable<275> {
    virtual u8 is_long(void*);
    char pad_4[114];
    slot_table_0038f2dc shorts;
    char pad_1[3304];
    slot_table_0038f2dc longs;
};

u16* fn_0038f2dc(slot_owner_0038f2dc* s, u32 slot, void* id) {
    int i = slot;
    if (slot == 3) i = 2;
    return s->is_long(id) ? s->longs.v[i].v : s->shorts.v[i].v;
}

struct slot_table_003900e8 {
    slot_pair other[1];
    slot_pair v[4];
};

struct slot_owner_003900e8 : slot_vtable<275> {
    virtual u8 is_long(void*);
    char pad_4[144];
    slot_table_003900e8 shorts;
    char pad_1[3304];
    slot_table_003900e8 longs;
};

u16* fn_003900e8(slot_owner_003900e8* s, u32 slot, void* id) {
    int i = slot;
    if (slot == 3) i = 2;
    return s->is_long(id) ? s->longs.v[i].v : s->shorts.v[i].v;
}

struct slot_table_003907b0 {
    slot_pair other[1];
    slot_pair v[4];
};

struct slot_owner_003907b0 : slot_vtable<275> {
    virtual u8 is_long(void*);
    char pad_4[156];
    slot_table_003907b0 shorts;
    char pad_1[3304];
    slot_table_003907b0 longs;
};

u16* fn_003907b0(slot_owner_003907b0* s, u32 slot, void* id) {
    int i = slot;
    if (slot == 3) i = 2;
    return s->is_long(id) ? s->longs.v[i].v : s->shorts.v[i].v;
}

}
