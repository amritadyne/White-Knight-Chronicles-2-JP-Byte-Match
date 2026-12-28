import os,re; S=os.environ['S']
h=open('include/wkc2_xstring.h').read()
P='''#include "wkc2.h"
extern "C" { __SIZE_TYPE__ strlen(const char*) __asm__("fn_00bc8710"); void* memcpy(void*, const void*, __SIZE_TYPE__) __asm__("fn_00bc8580"); void* memmove(void*, const void*, __SIZE_TYPE__) __asm__("fn_00bc96b0"); }
'''
h=h.replace('return fn_00b93984(s);','return strlen(s);').replace('return fn_00b90ec8(d, s, n);','return (char*)memcpy(d, s, n);').replace('return fn_00b9148c(d, s, n);','return (char*)memmove(d, s, n);').replace('fn_00bce340','fn_00bcde30')
s=P+h.replace('#include "wkc2.h"','')+'struct S_X { char p[20]; const char* m; };\nextern "C" Ss fn_X(const S_X* s) { return Ss(s->m); }\n'
open(S+'/xs2.cpp','w').write(s)
