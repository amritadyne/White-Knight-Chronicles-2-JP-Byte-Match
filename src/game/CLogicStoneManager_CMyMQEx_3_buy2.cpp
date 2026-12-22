#include "wkc2.h"

// Dinkumware vector<T>::_Buy with the string copy constructor out of line.

namespace std {
struct exception {
    exception() throw() {}
    virtual ~exception() throw();
    virtual const char* what() const throw();
};
enum { _BUF_SIZE = 16 };
struct string {
    int _Alval;
    union { char _Buf[_BUF_SIZE]; char* _Ptr; } _Bx;
    unsigned int _Mysize;
    unsigned int _Myres;
    string(const char* s);
    string(const string& r);
    ~string() { _Tidy(true); }
    void _Tidy(bool _Built = false, unsigned int _Newsize = 0) throw();
    string& assign(const string& r, unsigned int pos, unsigned int n);
};
struct logic_error : exception {
    string _Str;
    explicit logic_error(const string& m) : _Str(m) {}
    virtual ~logic_error() throw();
    virtual const char* what() const throw();
};
struct out_of_range : logic_error {
    explicit out_of_range(const string& m) : logic_error(m) {}
    virtual ~out_of_range() throw();
};
}
extern "C" void* fn_00bc3620(unsigned int size, int kind);
template <class T, int K> struct ivector {
    int _Alval;
    T* _Myfirst;
    T* _Mylast;
    T* _Myend;
    unsigned int max_size() const { return (unsigned int)-1 / sizeof(T); }
    static void _Xlen() { throw std::out_of_range("vector<T> too long"); }
    bool _Buy(unsigned int _Capacity);
};
template <class T, int K> bool ivector<T, K>::_Buy(unsigned int _Capacity)
{
    _Myfirst = 0;
    _Mylast = 0;
    _Myend = 0;
    if (_Capacity == 0)
        return false;
    else if (max_size() < _Capacity)
        _Xlen();
    else {
        _Myfirst = (T*)fn_00bc3620(_Capacity * sizeof(T), K);
        _Mylast = _Myfirst;
        _Myend = _Myfirst + _Capacity;
    }
    return true;
}
struct rec28 { int w[7]; };
template bool ivector<int, 2>::_Buy(unsigned int);
template bool ivector<unsigned int, 2>::_Buy(unsigned int);
template bool ivector<rec28, 4>::_Buy(unsigned int);
