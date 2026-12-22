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
struct bits_003deb84_words {
    u8 pad[0x3d00];
    u16 w[176];
};
struct bits_003deb84 {
    int f_0;
    bits_003deb84_words* m_bits;
    bool test(int i) const;
};
bool bits_003deb84::test(int i) const
{
    if (i < 0 || m_bits == 0)
        return false;
    if ((unsigned int)i > 2815)
        throw std::out_of_range("invalid bitset<N> position");
    return (m_bits->w[(unsigned int)i / 16] >> ((unsigned int)i % 16)) & 1;
}

struct bits_003ded10_words {
    u8 pad[0x5c0];
    u16 w[8];
};
struct bits_003ded10 {
    int f_0;
    int f_4;
    bits_003ded10_words* m_bits;
    bool test(int i) const;
};
bool bits_003ded10::test(int i) const
{
    if (i < 0 || m_bits == 0)
        return false;
    if ((unsigned int)i > 127)
        throw std::out_of_range("invalid bitset<N> position");
    return (m_bits->w[(unsigned int)i / 16] >> ((unsigned int)i % 16)) & 1;
}

struct bits_003def2c_words {
    u8 pad[0x42a0];
    u16 w[16];
};
struct bits_003def2c {
    int f_0;
    bits_003def2c_words* m_bits;
    bool test(int i) const;
};
bool bits_003def2c::test(int i) const
{
    if (i < 0 || m_bits == 0)
        return false;
    if ((unsigned int)i > 255)
        throw std::out_of_range("invalid bitset<N> position");
    return (m_bits->w[(unsigned int)i / 16] >> ((unsigned int)i % 16)) & 1;
}

struct bits_003df148_words {
    u16 w[32];
};
struct bits_003df148 {
    int f_0;
    int f_4;
    bits_003df148_words* m_bits;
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

struct bits_003df398_words {
    u8 pad[0x3c00];
    u16 w[128];
};
struct bits_003df398 {
    int f_0;
    bits_003df398_words* m_bits;
    bool test(int i) const;
};
bool bits_003df398::test(int i) const
{
    if (i < 0 || m_bits == 0)
        return false;
    if ((unsigned int)i > 2047)
        throw std::out_of_range("invalid bitset<N> position");
    return (m_bits->w[(unsigned int)i / 16] >> ((unsigned int)i % 16)) & 1;
}

struct bits_003df5b4_words {
    u16 w[512];
};
struct bits_003df5b4 {
    int f_0;
    bits_003df5b4_words* m_bits;
    bool test(int i) const;
};
bool bits_003df5b4::test(int i) const
{
    if (i < 0 || m_bits == 0)
        return false;
    if ((unsigned int)i > 8191)
        throw std::out_of_range("invalid bitset<N> position");
    return (m_bits->w[(unsigned int)i / 16] >> ((unsigned int)i % 16)) & 1;
}

struct bits_003df7c8_words {
    u16 w[512];
};
struct bits_003df7c8 {
    int f_0;
    bits_003df7c8_words* m_bits;
    bool set(int i, bool v);
};
bool bits_003df7c8::set(int i, bool v)
{
    if (i < 0 || m_bits == 0)
        return false;
    if ((unsigned int)i > 8191)
        throw std::out_of_range("invalid bitset<N> position");
    if (v)
        m_bits->w[(unsigned int)i / 16] |= 1 << ((unsigned int)i % 16);
    else
        m_bits->w[(unsigned int)i / 16] &= ~(1 << ((unsigned int)i % 16));
    return true;
}
