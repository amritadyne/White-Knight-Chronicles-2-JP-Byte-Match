// The part of <ctype.h> Squirrel needs, as the original compiler saw it.
#ifndef CT_
#define CT_
extern "C" { extern const short *_Ctype; 
inline int isspace(int c){return _Ctype[c]&0x144;} inline int isdigit(int c){return _Ctype[c]&0x20;} inline int isalpha(int c){return _Ctype[c]&0x212;}
inline int isalnum(int c){return _Ctype[c]&0x232;} inline int isxdigit(int c){return _Ctype[c]&1;} inline int iscntrl(int c){return _Ctype[c]&0x80;}
inline int isprint(int c){return _Ctype[c]&0x23e;} inline int ispunct(int c){return _Ctype[c]&8;} inline int islower(int c){return _Ctype[c]&0x10;} inline int isupper(int c){return _Ctype[c]&2;}
inline int toupper(int c){return islower(c)?c-32:c;} inline int tolower(int c){return isupper(c)?c+32:c;} }
#endif
