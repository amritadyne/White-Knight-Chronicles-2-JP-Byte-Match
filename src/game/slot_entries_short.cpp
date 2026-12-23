// The entry of a slot, from the long or the short table.
#include "wkc2.h"

template <int N> struct slot_vtable : slot_vtable<N - 1> {
    virtual void unknown(char (*)[N]);
};

template <> struct slot_vtable<0> {
};

extern "C" {


struct slot_table_0038e72c {
    u16 other[4];
    u16 v[4];
};

struct slot_owner_0038e72c : slot_vtable<275> {
    virtual u8 is_long(void*);
    char pad_4[92];
    slot_table_0038e72c shorts;
    char pad_1[3320];
    slot_table_0038e72c longs;
};

u16* fn_0038e72c(slot_owner_0038e72c* s, u32 slot, void* id) {
    int i = slot;
    if (slot == 3) i = 2;
    return s->is_long(id) ? &s->longs.v[i] : &s->shorts.v[i];
}

struct slot_table_0038f90c {
    u16 other[4];
    u16 v[4];
};

struct slot_owner_0038f90c : slot_vtable<275> {
    virtual u8 is_long(void*);
    char pad_4[128];
    slot_table_0038f90c shorts;
    char pad_1[3308];
    slot_table_0038f90c longs;
};

u16* fn_0038f90c(slot_owner_0038f90c* s, u32 slot, void* id) {
    int i = slot;
    if (slot == 3) i = 2;
    return s->is_long(id) ? &s->longs.v[i] : &s->shorts.v[i];
}

struct slot_table_0038fca8 {
    u16 other[4];
    u16 v[4];
};

struct slot_owner_0038fca8 : slot_vtable<275> {
    virtual u8 is_long(void*);
    char pad_4[134];
    slot_table_0038fca8 shorts;
    char pad_1[3308];
    slot_table_0038fca8 longs;
};

u16* fn_0038fca8(slot_owner_0038fca8* s, u32 slot, void* id) {
    int i = slot;
    if (slot == 3) i = 2;
    return s->is_long(id) ? &s->longs.v[i] : &s->shorts.v[i];
}

}
