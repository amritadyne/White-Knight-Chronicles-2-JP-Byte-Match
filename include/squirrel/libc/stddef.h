// The part of <stddef.h> Squirrel needs, as the original compiler saw it.
#ifndef SD_
#define SD_
typedef __SIZE_TYPE__ size_t; typedef __PTRDIFF_TYPE__ ptrdiff_t;
#undef NULL
#define NULL 0
#endif
