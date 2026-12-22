#include "wkc2.h"

// Dinkumware _Xran (throw out_of_range) of ten template instantiations.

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
extern "C" void fn_00c3108c()
{
    throw std::out_of_range("invalid vector<T> subscript");
}
extern "C" void fn_00c3118c()
{
    throw std::out_of_range("invalid vector<T> subscript");
}
extern "C" void fn_00c3155c()
{
    throw std::out_of_range("invalid vector<T> subscript");
}
extern "C" void fn_00c3165c()
{
    throw std::out_of_range("invalid vector<T> subscript");
}
extern "C" void fn_00c325ec()
{
    throw std::out_of_range("invalid vector<T> subscript");
}
extern "C" void fn_00c3288c()
{
    throw std::out_of_range("invalid vector<T> subscript");
}
extern "C" void fn_00c3298c()
{
    throw std::out_of_range("invalid vector<T> subscript");
}
extern "C" void fn_00c32a8c()
{
    throw std::out_of_range("invalid vector<T> subscript");
}
extern "C" void fn_00c33108()
{
    throw std::out_of_range("invalid vector<T> subscript");
}
extern "C" void fn_00c35800()
{
    throw std::out_of_range("invalid vector<T> subscript");
}
