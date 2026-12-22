#include "wkc2.h"

extern "C" {

typedef unsigned short E;
typedef int int_type;
static inline bool eq_int_type(int_type a, int_type b) { return a == b; }
static inline int_type eof() { return -1; }
static inline int_type to_int_type(E c) { return (int_type)c; }
static inline E to_char_type(int_type c) { return (E)c; }
struct sb {
    virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3();
    virtual void vf4(); virtual void vf5(); virtual void vf6();
    virtual int_type underflow();
    char pad_4[28];
    E** _IGnext;
    char pad_24[12];
    E** _IGend;
    int _Gnavail() const { return *_IGnext != 0 ? (int)(*_IGend - *_IGnext) : 0; }
    E* gptr() const { return *_IGnext; }
    int_type sgetc() { return 0 < _Gnavail() ? to_int_type(*gptr()) : underflow(); }
};
struct isbi { sb* _Strbuf; bool _Got; E _Val; };
E fn_0102b3c0(isbi* a0) {
    int_type _Meta;
    if (a0->_Strbuf == 0 || eq_int_type(eof(), _Meta = a0->_Strbuf->sgetc()))
        a0->_Strbuf = 0;
    else
        a0->_Val = to_char_type(_Meta);
    a0->_Got = true;
    return a0->_Val;
}

}
