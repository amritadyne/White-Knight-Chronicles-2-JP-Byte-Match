#include "wkc2.h"

extern "C" {
void fn_00bada68(void*) throw();
}
struct ios_base {
    virtual ~ios_base() __asm__("fn_00bae268");
    static void operator delete(void* p) { fn_00bada68(p); }
    char pad[60];
};
struct basic_ios_w : ios_base {
    virtual ~basic_ios_w() {}
};
struct unk_0102934c_a0 : virtual basic_ios_w {
    int _Chcount;
    virtual ~unk_0102934c_a0();
};
unk_0102934c_a0::~unk_0102934c_a0() {}
struct unk_01029288_a0 : virtual basic_ios_w {
    virtual ~unk_01029288_a0();
};
unk_01029288_a0::~unk_01029288_a0() {}
