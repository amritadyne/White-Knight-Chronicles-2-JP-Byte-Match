# ptn.sh FILE NAME VAR: SSA partitions of VAR after coalescing, its PHIs and tied pairs
cp $1 $S/dmp/$2.cpp; cd $S/dmp; R=/home/user/White-Knight-Chronicles-2-JP-Byte-Match; rm -f $2.cpp.t*
$(ls $R/tools/ppu-gcc/bin/*g++ | head -1) -O2 -I$R/include -S $2.cpp -o $2.s -fdump-tree-optimized-details-blocks 2>&1 | head -3; f=$(ls $2.cpp.t*optimized)
sed -n '/^After Coalescing/,/^Coalesce List/p' $f | grep "^Partition" | grep "[( ]$3_" | cut -c1-200
sed -n '/^Sorted Coalesce/,/^$/p' $f | grep -n "[ )]$3_" | head -60
grep -n "# $3_.*PHI" $f | cut -c1-160
