import sys; from swd import *
a,f,t=sys.argv[1:4]; import os; r=compf(os.environ.get('FN','00bd4e7c'),77,open(f).read(),['-O2']); print(a,bat.sc(bat.target(a),r[1]),len(bat.target(a)),len(r[1])); bat.show(a,r[1],int(t))
