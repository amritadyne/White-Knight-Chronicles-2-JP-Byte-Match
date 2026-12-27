#include "wkc2.h"


struct record_source {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual int is_ready();
    virtual void vf5();
    virtual void* record();
};

static inline bool has_record(record_source* s) { return s->record() != 0; }

extern "C" {

static __attribute__((noinline)) int stub_003e91fc(void* p0, void* p1, int p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

u8 fn_003e9fe4(void* a0, record_source* s, int n) { if (!s) return 0; if (n <= 0) return 0; if (!has_record(s)) return 0; if (!s->is_ready()) return 0; return stub_003e91fc(a0, s->record(), n); }
}
