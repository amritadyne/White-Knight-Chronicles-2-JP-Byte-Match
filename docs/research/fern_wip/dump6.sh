# dump.sh FILE OUTDIR [flags]: GCC's dumps of FILE
D=$2; rm -rf $D; mkdir -p $D; R=/home/user/White-Knight-Chronicles-2-JP-Byte-Match; f=$(realpath $1); fl="$3"
cd $D && $R/tools/ppu-gcc/bin/ppu-lv2-g++ ${fl:--O2} -I$R/include -S $f -o x.s -fdump-tree-all -da -fsched-verbose=6 2>err; ls | wc -l; head -3 err
