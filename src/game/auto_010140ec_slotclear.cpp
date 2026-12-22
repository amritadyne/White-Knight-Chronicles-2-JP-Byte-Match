#include "wkc2.h"

extern "C" {

struct Slots { u16 s[3]; };
static inline u8 find(const Slots* a, u16 v) { for (u8 i = 0; i < 3; i++) if (a->s[i] == v) return i; return 0xff; }
void fn_010144c0(void* self, Slots* a, u16 v) {
    u8 i = find(a, v);
    if (i != 0xff) a->s[i] = 0xffff;
}

}
