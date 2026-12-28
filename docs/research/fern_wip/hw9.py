from hv1 import *; from cds import *
b='#include "wkc2.h"\n'+open(S+'/best/00e6e998.cpp').read() if 'wkc2.h' not in open(S+'/best/00e6e998.cpp').read() else open(S+'/best/00e6e998.cpp').read()
init('00e6e998',b); raw(b,n=1,m=60)
