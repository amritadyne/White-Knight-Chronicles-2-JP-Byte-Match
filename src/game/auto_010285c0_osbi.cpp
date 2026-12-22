#include "wkc2.h"

extern "C" {

typedef unsigned short E;
typedef int int_type;
struct sb {
    virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3();
    virtual int_type overflow(int_type);
    char pad_4[32];
    E** _IPnext;
    char pad_28[12];
    E** _IPend;
    int _Pnavail() const { return *_IPnext != 0 ? (int)(*_IPend - *_IPnext) : 0; }
    E* _Pninc() { return (*_IPnext)++; }
    int_type sputc(E c) { return 0 < _Pnavail() ? (int_type)(*_Pninc() = c) : overflow((int_type)c); }
};
struct osbi { bool _Failed; sb* _Strbuf; };
static inline bool eq_int_type(int_type a, int_type b) { return a == b; }
static inline int_type eof() { return -1; }
osbi* fn_0102b2fc(osbi* a0, E a1) {
    if (a0->_Strbuf == 0 || eq_int_type(eof(), a0->_Strbuf->sputc(a1))) a0->_Failed = true;
    return a0;
}

}
