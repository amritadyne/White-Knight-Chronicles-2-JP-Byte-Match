#include "wkc2.h"

extern "C" {

int fn_00c86adc(const char*);
int fn_00c87090(char*, int, const char*, ...);
struct hkStreamWriter {
    virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3(); virtual void vf4();
    virtual int write(const void*, int);
};
struct hkOstream { void* vt; int m_ref; hkStreamWriter* m_writer; };
struct hkBool { char m_bool; };
extern char g_00ca2ba0_0[];
extern char g_00ca2ba0_1[];
hkOstream* fn_00ca2ba0(hkOstream* a0, hkBool a1) {
    hkStreamWriter* w = a0->m_writer;
    const char* s = a1.m_bool ? g_00ca2ba0_0 : g_00ca2ba0_1;
    w->write(s, fn_00c86adc(s));
    return a0;
}

}
