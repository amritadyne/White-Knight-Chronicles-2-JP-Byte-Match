mkdir -p build/try/dd; (echo '#include "wkc2.h"'; cat $S/keep/hj_$1.cpp) > build/try/dd/$1.cpp; N=$2 sh $S/dd.sh build/try/dd/$1.cpp -O3 -fno-strict-aliasing -fno-exceptions
