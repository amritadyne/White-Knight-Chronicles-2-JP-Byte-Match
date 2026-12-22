// The part of <math.h> Squirrel needs, as the original compiler saw it.
#ifndef math_H
#define math_H
extern "C" { double fmod(double,double); double pow(double,double); double floor(double); }
extern "C" { double sqrt(double),fabs(double),sin(double),cos(double),asin(double),acos(double),log(double),log10(double),tan(double),atan(double),atan2(double,double),ceil(double),exp(double); }
#define RAND_MAX 32767
#endif
