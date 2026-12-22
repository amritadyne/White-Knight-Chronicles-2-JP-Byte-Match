#include "wkc2.h"
extern "C" void fn_00c86d2c(void*, const void*, int);
struct oa_writer {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual int write(const void*, int);
};
struct oa_archive {
    char pad_0[8];
    oa_writer* m_writer;
    u8 m_byteSwap;
};
extern "C" void fn_00ca1600(oa_archive* a0, const void* array, int n) {
    if (a0->m_byteSwap) {
        char buf[512] __attribute__((aligned(8)));
        int left = n * 4;
        const char* src = (const char*)array;
        int lastBytes = left % 512;
        int lastCount = lastBytes / 4;
        int nbytes = 512;
        int count = 128;
        while (left > 0) {
            if (left < 512) {
                nbytes = lastBytes;
                count = lastCount;
            }
            fn_00c86d2c(buf, src, nbytes);
            char* p = buf;
            for (int i = 0; i < count; i++) {
                char t = p[0]; p[0] = p[3]; p[3] = t;
                t = p[1]; p[1] = p[2]; p[2] = t;
                p += 4;
            }
            a0->m_writer->write(buf, nbytes);
            left -= nbytes;
            src += nbytes;
        }
    } else {
        a0->m_writer->write(array, n * 4);
    }
}
