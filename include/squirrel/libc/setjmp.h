// The part of <setjmp.h> Squirrel needs, as the original compiler saw it.
#ifndef SJ_
#define SJ_
typedef int jmp_buf[136]; extern "C" int _Setjmp(jmp_buf); extern "C" void _Longjmp(jmp_buf,int);
#define setjmp _Setjmp
#define longjmp _Longjmp
#endif
