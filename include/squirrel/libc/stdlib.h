// The part of <stdlib.h> Squirrel needs, as the original compiler saw it.
#ifndef stdlib_H
#define stdlib_H
#include "stddef.h"
extern "C" { void*malloc(size_t); void free(void*); void*realloc(void*,size_t); int abs(int); int atoi(const char*); double _Stod(const char*,char**,long); double atof(const char*); long strtol(const char*,char**,int); unsigned long strtoul(const char*,char**,int); int rand(void); void srand(unsigned); void abort(void); void qsort(void*,size_t,size_t,int(*)(const void*,const void*)); }
extern "C" { char*getenv(const char*); int system(const char*); }
inline double strtod(const char*s,char**e){return _Stod(s,e,0);}
#endif
