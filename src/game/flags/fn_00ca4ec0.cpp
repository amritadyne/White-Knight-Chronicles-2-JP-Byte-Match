#include "wkc2.h"

extern "C" {

void* fn_00c8f588(u32, int, int);
void fn_00ca5874(void*, int);

struct unk_00ca4ec0_tm6dc8;
struct unk_00ca4ec0_tm6dc8 {
    u32 f_0;
};
__thread unk_00ca4ec0_tm6dc8 tls_00ca4ec0_0;
void* fn_00ca4ec0(void) {
    void* t0;
    t0 = fn_00c8f588((u32)((&tls_00ca4ec0_0)->f_0), (int)(36), (int)(22));
    FIELD(u16, t0, 4) = (u16)(36);
    fn_00ca5874((void*)(t0), (int)(-1));
    return (void*)(t0);
}

}
