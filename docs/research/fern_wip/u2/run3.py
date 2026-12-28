import sys,ast; ARGK=sys.argv[1:]; sys.argv=['x']
import importlib
M=importlib.import_module(ARGK[0]); from ins5 import sh
for a in ARGK[1:]: sh(a,M.X[ast.literal_eval(a)])
