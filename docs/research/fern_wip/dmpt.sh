# dmpt.sh FILE PASS FLAGS: tree dump of a pass
cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match; d=$S/dmp; mkdir -p $d; rm -f $d/*; f=$1; p=$2; shift 2
cp $f $d/a.cpp; ROOT=$PWD; cd $d; $ROOT/tools/ppu-gcc/bin/ppu-lv2-g++ -B$ROOT/tools/ppu-gcc/libexec/gcc/ppu-lv2/4.1.1/ -B$ROOT/tools/ppu-gcc/bin/ppu-lv2- -I$ROOT/include -I$S/inc "$@" -fdump-tree-$p -c -o a.o a.cpp; ls $d | head
