#include "wkc2.h"

extern "C" {
void fn_00bada68(void*) throw();
}
struct ios_base {
    virtual ~ios_base() __asm__("fn_00bae268");
    static void operator delete(void* p) { fn_00bada68(p); }
    char pad[60];
};
struct basic_ios : ios_base {
    virtual ~basic_ios() {}
};
struct unk_01025340_a0 : virtual basic_ios {
    int _Chcount;
    virtual ~unk_01025340_a0();
};
unk_01025340_a0::~unk_01025340_a0() {}
struct unk_01025404_a0 : virtual basic_ios {
    virtual ~unk_01025404_a0();
};
unk_01025404_a0::~unk_01025404_a0() {}
