// The part of <stdio.h> Squirrel needs, as the original compiler saw it.
#include "stddef.h"
#include "stdarg.h"
extern "C" { int sprintf(char*,const char*,...); int printf(const char*,...); int vsprintf(char*,const char*,va_list); int vprintf(const char*,va_list); }
#ifndef SF_
#define SF_
struct FILE; extern "C" { FILE*fopen(const char*,const char*); int fclose(FILE*); size_t fread(void*,size_t,size_t,FILE*); size_t fwrite(const void*,size_t,size_t,FILE*); int fseek(FILE*,long,int); long ftell(FILE*); int fflush(FILE*); int feof(FILE*); int fgetc(FILE*); int remove(const char*); int rename(const char*,const char*); int getc(FILE*); extern FILE*stdin,*stdout,*stderr; }
#define SEEK_SET 0
#define SEEK_CUR 1
#define SEEK_END 2
#endif
