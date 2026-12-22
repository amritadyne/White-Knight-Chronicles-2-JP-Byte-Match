#include "wkc2.h"

extern "C" {

typedef int int_type;
typedef unsigned short E;
static inline bool eq_int_type(int_type a, int_type b) { return a == b; }
static inline int_type eof() { return -1; }
static inline int_type to_int_type(E c) { return (unsigned short)c; }
struct sb {
    virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3();
    virtual void vf4(); virtual void vf5(); virtual void vf6();
    virtual int_type underflow();
    char pad_4[28];
    E** _IGnext;
    char pad_24[44];
    long long* _A;
    long long* _B;
    E* _Gninc() { ++*_A; ++*_B; return (*_IGnext)++; }
};
int_type fn_0102819c(sb* a0) {
    return eq_int_type(eof(), a0->underflow()) ? eof() : to_int_type(*a0->_Gninc());
}

}
