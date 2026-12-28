# dump.sh FILE NAME FLAGS: all tree dumps in $S/dmp/NAME.cpp.t*
cp $1 $S/dmp/$2.cpp; cd $S/dmp; rm -f $2.cpp.t*; R=/home/user/White-Knight-Chronicles-2-JP-Byte-Match
shift; n=$1; shift; $(ls $R/tools/ppu-gcc/bin/*g++ | head -1) -maltivec -mabi=altivec "$@" -I$R/include -S -fdump-tree-all $n.cpp -o $n.s 2>&1 | head -5
