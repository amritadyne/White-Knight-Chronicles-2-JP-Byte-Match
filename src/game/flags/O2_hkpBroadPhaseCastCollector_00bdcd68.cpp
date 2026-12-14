// From tools/lift.py: matches at -O2 but not with the -fno-strict-aliasing
// of the rest of the Havok units (config/flags.txt).
#include "wkc2.h"

extern "C" {

struct bv_u320_u324_u328_s12 { u32 f_0; u32 f_4; u32 f_8; };
void fn_0002b8ec(bv_u320_u324_u328_s12, void*, int);

struct unk_00bdcd68_a3 {
    virtual void vf0(void);
};
void fn_00bdcd68(void* a0, bv_u320_u324_u328_s12 a1, unk_00bdcd68_a3* a3) throw() {
    a3->vf0();
    fn_0002b8ec((bv_u320_u324_u328_s12)(a1), (void*)(a0), (int)(0));
}

}
