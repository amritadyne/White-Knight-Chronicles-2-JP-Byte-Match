// The part of <string.h> Squirrel needs, as the original compiler saw it.
#ifndef string_H
#define string_H
#include "stddef.h"
extern "C" { void*memcpy(void*,const void*,size_t); void*memmove(void*,const void*,size_t); void*memset(void*,int,size_t); int memcmp(const void*,const void*,size_t); size_t strlen(const char*); int strcmp(const char*,const char*); int strncmp(const char*,const char*,size_t); char*strcpy(char*,const char*); char*strncpy(char*,const char*,size_t); char*strstr(const char*,const char*); char*strchr(const char*,int); char*strcat(char*,const char*); }
extern "C" char*strtok(char*,const char*);
#ifndef SS_
#define SS_
extern "C" char*_CStrstr(const char*,const char*);
#define strstr _CStrstr
#endif
#endif
