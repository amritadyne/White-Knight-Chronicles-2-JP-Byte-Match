#include "wkc2.h"

extern "C" {


struct unk_00c9151c_a0 {
    virtual void vf0();
    virtual void vf1(void);
    u16 f_4;
    short f_6;
};
void fn_00c9151c(unk_00c9151c_a0* a0) {
    if (a0->f_4 != 0) {
        if (--a0->f_6 == 0) a0->vf1();
    }
}

}
