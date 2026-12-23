#!/bin/sh
# asm.sh FILE [flags]: compile and disassemble briefly
cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
f=$1; shift
tools/ppu-gcc/bin/ppu-lv2-g++ -Btools/ppu-gcc/libexec/gcc/ppu-lv2/4.1.1/ -Btools/ppu-gcc/bin/ppu-lv2- ${FL:--O2} "$@" -Iinclude -c $f -o build/try/asm.o 2>&1 | head -20
tools/ppu-gcc/bin/ppu-lv2-objdump -dr build/try/asm.o | sed -n 's/^[0-9a-f]* <\(.*\)>:/\1:/p; s/^ *[0-9a-f]*:\t[0-9a-f ]*\t/   /p; s/.*R_PPC64[^\t]*\t/      reloc /p' | sed 's/\s*<\.[^>]*>//'
