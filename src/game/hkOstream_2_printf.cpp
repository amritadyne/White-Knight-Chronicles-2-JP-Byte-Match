#include "wkc2.h"
typedef __builtin_va_list va_list;
#define va_start(a, b) __builtin_va_start(a, b)
#define va_end(a) __builtin_va_end(a)

extern "C" {

int fn_00c86adc(const char*);
int fn_00c870dc(char*, int, const char*, va_list);
struct hkStreamWriter {
    virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3(); virtual void vf4();
    virtual int write(const void*, int);
};
struct hkOstream { void* vt; int m_ref; hkStreamWriter* m_writer; };
void fn_00ca2ce4(hkOstream* a0, const char* a1, ...) {
    char buf[10024];
    va_list ap;
    va_start(ap, a1);
    fn_00c870dc(buf, 10024, a1, ap);
    va_end(ap);
    a0->m_writer->write(buf, fn_00c86adc(buf));
}

}
