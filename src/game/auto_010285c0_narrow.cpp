#include "wkc2.h"

extern "C" {

struct ct {
    virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3(); virtual void vf4();
    virtual void vf5(); virtual void vf6(); virtual void vf7(); virtual void vf8(); virtual void vf9();
    virtual void vf10(); virtual void vf11();
    virtual char vf12(unsigned short, int);
    int m_ref; unsigned short* m_table;
};
const unsigned short* fn_01028f0c(ct* a0, const unsigned short* lo, const unsigned short* hi, unsigned short* dest) {
    for (; lo != hi; ++lo, ++dest) {
        *dest = a0->m_table[(unsigned char)a0->vf12(*lo, 0)];
    }
    return hi;
}

}
