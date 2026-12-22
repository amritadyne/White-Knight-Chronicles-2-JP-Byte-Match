#include "wkc2.h"

extern "C" {

typedef unsigned short E;
void fn_00bada68(void*);
void fn_00bbffc0(E*, const E*, unsigned int);
enum { _BUF_SIZE = 8 };
struct wstr {
    int _Alval;
    union { E _Buf[_BUF_SIZE]; E* _Ptr; } _Bx;
    unsigned int _Mysize;
    unsigned int _Myres;
    E* _Myptr() { return _BUF_SIZE <= _Myres ? _Bx._Ptr : _Bx._Buf; }
    void _Eos(unsigned int n) { _Mysize = n; _Myptr()[n] = 0; }
};
void fn_0102b77c(wstr* s, bool _Built, unsigned int _Newsize) {
    if (_Built && _BUF_SIZE <= s->_Myres) {
        E* _Ptr = s->_Bx._Ptr;
        if (0 < _Newsize)
            fn_00bbffc0(s->_Bx._Buf, _Ptr, _Newsize);
        fn_00bada68(_Ptr);
    }
    s->_Myres = _BUF_SIZE - 1;
    s->_Mysize = _Newsize;
    s->_Bx._Buf[(int)_Newsize] = 0;
}
}
