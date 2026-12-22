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
struct bits_003e1df4_bs {
    u16 w[176];
    void put(unsigned int i, bool v) {
        if (v)
            w[i / 16] |= 1 << (i % 16);
        else
            w[i / 16] &= ~(1 << (i % 16));
    }
};
struct bits_003e1df4_words {
    u8 pad[0x3d00];
    bits_003e1df4_bs bs;
};
struct bits_003e1df4 {
    int f_0;
    bits_003e1df4_words* m_bits;
    bool set(int i, bool v);
};
bool bits_003e1df4::set(int i, bool v)
{
    if (i < 0 || m_bits == 0)
        return false;
    if ((unsigned int)i > 2815)
        throw std::out_of_range("invalid bitset<N> position");
    m_bits->bs.put(i, v);
    return true;
}

struct bits_003e1fd4_bs {
    u16 w[176];
    void put(unsigned int i, bool v) {
        if (v)
            w[i / 16] |= 1 << (i % 16);
        else
            w[i / 16] &= ~(1 << (i % 16));
    }
};
struct bits_003e1fd4_words {
    u8 pad[0x3e60];
    bits_003e1fd4_bs bs;
};
struct bits_003e1fd4 {
    int f_0;
    bits_003e1fd4_words* m_bits;
    bool set(int i, bool v);
};
bool bits_003e1fd4::set(int i, bool v)
{
    if (i < 0 || m_bits == 0)
        return false;
    if ((unsigned int)i > 2815)
        throw std::out_of_range("invalid bitset<N> position");
    m_bits->bs.put(i, v);
    return true;
}

struct bits_003e21b4_bs {
    u16 w[16];
    void put(unsigned int i, bool v) {
        if (v)
            w[i / 16] |= 1 << (i % 16);
        else
            w[i / 16] &= ~(1 << (i % 16));
    }
};
struct bits_003e21b4_words {
    u8 pad[0x3fc0];
    bits_003e21b4_bs bs;
};
struct bits_003e21b4 {
    int f_0;
    bits_003e21b4_words* m_bits;
    bool set(int i, bool v);
};
bool bits_003e21b4::set(int i, bool v)
{
    if (i < 0 || m_bits == 0)
        return false;
    if ((unsigned int)i > 255)
        throw std::out_of_range("invalid bitset<N> position");
    m_bits->bs.put(i, v);
    return true;
}
