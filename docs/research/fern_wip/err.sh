# err.sh MODULE ADDR KEY: compile errors of one variant
python3 - "$1" "$2" "$3" > build/try/err_x.cpp <<'P'
import sys,os,io,contextlib; sys.path.insert(0,os.environ['S'])
import importlib
with contextlib.redirect_stdout(io.StringIO()): m=importlib.import_module(sys.argv[1])
print(dict(m.F[sys.argv[2]])[sys.argv[3]])
P
python3 tools/try.py build/try/err_x.cpp -O3 2>&1 | grep -iE "error|symbol|not" | head -6 | cut -c1-300
