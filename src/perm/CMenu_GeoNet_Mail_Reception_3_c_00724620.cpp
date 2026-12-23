/* Two flags of an interface element set from counts. */
#include "wkc2.h"

struct Flags {
    u8 f_0;
};
struct Info {
    char pad_0[11702];
    u16 count;
};
struct Owner {
    char pad_0[1000];
    Flags flags;
};
struct Screen {
    char pad_0[36];
    Owner* owner;
    char pad_28[5496];
    u16 count;
};
struct Element {
    char pad_0[404];
    u32 id;
};
extern "C" {

void fn_0004dfc8(Flags*, u32, int, int, bool);

Info* fn_006ab988(Owner*);

void fn_00724620(Screen* a, Element* b) {
    Owner* o = a->owner;
    u32 id = b->id;
    fn_0004dfc8(&o->flags, id, 1046, 1, fn_006ab988(o)->count > 6);
    fn_0004dfc8(&o->flags, id, 1041, 1, a->count > 1);
}

}
