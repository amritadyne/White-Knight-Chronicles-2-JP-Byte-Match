# auto.sh ADDR...: every automatic search on the best source of each address
cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
mkl(){ python3 - "$@" <<'P'
import sys,glob,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary
for a in sys.argv[1:]:
    if os.path.exists('build/try/ti/done/%s.cpp'%a): continue
    F=glob.glob('build/heron/u?/%s.cpp'%a)
    if F: print(min(F,key=lambda p:vary.score(vary.resolve(open(p).read()))[0]))
P
}
T=/tmp/claude-0/auto.$$; export MX=0.9 LIM=${LIM:-30}
for t in vi ty zt pur ty; do mkl "$@" > $T; [ -s $T ] && python3 build/heron/$t.py build/heron/uh $T </dev/null; done
mkl "$@" > $T; [ -s $T ] && python3 build/heron/addf.py $T
mkl "$@" > $T; [ -s $T ] && python3 build/heron/greedy.py build/heron/uh $(cat $T) </dev/null | tail -20
