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
extern char g_00ca2abc_0[];
hkOstream* fn_00ca2abc(hkOstream* a0, const char* a1) {
    hkStreamWriter* w = a0->m_writer;
    if (a1) {
        w->write(a1, fn_00c86adc(a1));
    } else {
        w->write(g_00ca2abc_0, 6);
    }
    return a0;
}

}
