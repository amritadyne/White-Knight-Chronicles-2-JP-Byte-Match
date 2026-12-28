"isv.py ADDR FILE [FLAGS]"
import sys; sys.path[:0]=['build/instr','tools/research/regsolve']
import types
src=open('build/instr/solve.py').read().split("if __name__")[0]; exec(src)
a=int(sys.argv[1],16); f=sys.argv[3].split() if len(sys.argv)>3 else '-O3 -fno-strict-aliasing -fno-exceptions'.split()
d=P.flags_at(a); print(repr(d)); fl=' '.join(f) if isinstance(d,str) else type(d)(f)
solve(a, open(sys.argv[2]).read(), fl)
