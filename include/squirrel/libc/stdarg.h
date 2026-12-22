// The part of <stdarg.h> Squirrel needs, as the original compiler saw it.
#ifndef SA_
#define SA_
typedef __builtin_va_list va_list;
#define va_start(a,b) __builtin_va_start(a,b)
#define va_arg(a,b) __builtin_va_arg(a,b)
#define va_end(a) __builtin_va_end(a)
#endif
