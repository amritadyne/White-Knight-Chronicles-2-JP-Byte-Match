#include "wkc2.h"
struct R_00ca4c28 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5();  virtual int read(void* p, int n); int m_4; R_00ca4c28* m_8; };
extern "C" int fn_00ca4c28(R_00ca4c28* self, char* b0, int n) { char* b = b0;
    int r = 0;
    while (r < n) {
        int k = self->m_8->read((char*)b + r, n - r);
        r += k;
        if (k == 0) return r;
    }
    return n;
}
struct R_00ca4d58 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6();  virtual int read(void* p, int n); int m_4; R_00ca4d58* m_8; };
extern "C" int fn_00ca4d58(R_00ca4d58* self, char* b0, int n) { char* b = b0;
    int r = 0;
    while (r < n) {
        int k = self->m_8->read((char*)b + r, n - r);
        r += k;
        if (k == 0) return r;
    }
    return n;
}
