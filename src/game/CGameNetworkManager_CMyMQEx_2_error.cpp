#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
namespace std {
struct exception {
    exception() throw() {}
    virtual ~exception() throw() __asm__("fn_010565f4");
    virtual const char* what() const throw();
};
enum { _BUF_SIZE = 16 };
struct string {
    int _Alval;
    union { char _Buf[_BUF_SIZE]; char* _Ptr; } _Bx;
    unsigned int _Mysize;
    unsigned int _Myres;
    char* _Myptr() { return _BUF_SIZE <= _Myres ? _Bx._Ptr : _Bx._Buf; }
    void _Eos(unsigned int n) { _Mysize = n; _Myptr()[n] = 0; }
    void _Tidy(bool _Built = false, unsigned int _Newsize = 0) {
        if (!_Built)
            ;
        else if (_BUF_SIZE <= _Myres) {
            char* _Ptr = _Bx._Ptr;
            ::operator delete(_Ptr);
        }
        _Myres = _BUF_SIZE - 1;
        _Mysize = _Newsize;
        _Bx._Buf[(int)_Newsize] = 0;
    }
    ~string() { _Tidy(true); }
};
struct logic_error : exception {
    string _Str;
    virtual ~logic_error() throw() {}
    virtual const char* what() const throw();
};
struct unk_00bd7668 : logic_error {
    virtual ~unk_00bd7668() throw();
};
unk_00bd7668::~unk_00bd7668() throw() {}
}
