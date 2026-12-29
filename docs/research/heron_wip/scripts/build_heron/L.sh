cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
python3 tools/research/asm.py "$@" | sed 's/clrldi \(r[0-9]*,r[0-9]*\),32/ext \1/; s/cr7,//; s/(other toc)/T/; s/(same file)/L/; s/ \[.*\]//; s/^ *//'
