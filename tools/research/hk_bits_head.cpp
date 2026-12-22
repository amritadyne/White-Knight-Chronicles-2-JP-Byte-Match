#include "wkc2.h"

void operator delete(void* p) throw();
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
    string(const string& r) { _Tidy(); assign(r, 0, (unsigned int)-1); }
    ~string() { _Tidy(true); }
    void _Tidy(bool _Built = false, unsigned int _Newsize = 0) {
        if (!_Built)
            ;
        else if (_BUF_SIZE <= _Myres)
            ::operator delete(_Bx._Ptr);
        _Myres = _BUF_SIZE - 1;
        _Mysize = _Newsize;
        _Bx._Buf[(int)_Newsize] = 0;
    }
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
struct bitwords_512 { u16 w[32]; };
struct bits_003df148 {
    int f_0;
    int f_4;
    bitwords_512* m_bits;
    bool test(int i) const;
};
bool bits_003df148::test(int i) const
{
    if (i < 0 || m_bits == 0)
        return false;
    if ((unsigned int)i > 511)
        throw std::out_of_range("invalid bitset<N> position");
    return (m_bits->w[(unsigned int)i / 16] >> ((unsigned int)i % 16)) & 1;
}
// as ._ZNK13bits_003df1484testEi 003df148
