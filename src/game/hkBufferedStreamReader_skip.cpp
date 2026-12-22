#include "wkc2.h"

extern "C" {

void fn_00c86d2c(void*, const void*, int);
struct rdr {
    virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3(); virtual void vf4();
    virtual void vf5(); virtual void vf6(); virtual void vf7(); virtual void vf8(); virtual void vf9();
    virtual void vf10(); virtual void vf11(); virtual void vf12();
    virtual int refill();
    int m_ref; int m_stream; char* m_begin; int m_current; int m_size;
};
int fn_00ca3418(rdr* a0, int a1) {
    int left = a1;
    int avail = a0->m_size - a0->m_current;
    while (left > avail) {
        left -= avail;
        if (a0->refill() != 0) {
            return a1 - left;
        }
        avail = a0->m_size - a0->m_current;
    }
    a0->m_current += left;
    return a1;
}

}
