#include "wkc2.h"

extern "C" {

struct rd {
    virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3(); virtual void vf4();
    virtual int read(void*, int);
};
inline int hkMin(int a, int b) { return a < b ? a : b; }
int fn_00ca321c(rd* a0, int a1) {
    char buf[512];
    int left = a1;
    while (left != 0) {
        int n = a0->read(buf, left < 512 ? left : 512);
        if (n == 0) break;
        left -= n;
    }
    return a1 - left;
}

}
