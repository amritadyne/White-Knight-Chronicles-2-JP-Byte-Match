/* A call on a member object, if it is in use. */
#include "wkc2.h"

struct Member {
    char pad_0[1776];
    u32 used;
};
struct Parent {
    char pad_0[4728];
    Member member;
};
struct Object {
    Parent* parent;
    char pad_4[20];
    u32 f_18;
    u32 f_1c;
};
extern "C" {

int fn_001cfc48(Member*, u32, u32);

int fn_001c9e28(Object* a) {
    Member* m = &a->parent->member;
    if (m->used) {
        fn_001cfc48(m, a->f_18, a->f_1c);
        return 1;
    }
    return 0;
}

}
