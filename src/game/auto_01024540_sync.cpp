#include "wkc2.h"

extern "C" {

typedef int int_type;
struct FILE;
int fn_00b903c8(FILE*);
static inline bool eq_int_type(int_type a, int_type b) { return a == b; }
static inline int_type eof() { return -1; }
struct filebuf {
    virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3();
    virtual int_type overflow(int_type = eof());
    char pad_4[104];
    FILE* _Myfile;
};
int fn_010246dc(filebuf* a0) {
    return (a0->_Myfile == 0
        || eq_int_type(eof(), a0->overflow())
        || 0 <= fn_00b903c8(a0->_Myfile) ? 0 : -1);
}

}
