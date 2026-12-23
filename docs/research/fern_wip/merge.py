import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from near import *
b=load(); pickle.dump(b,open('build/beam/zz_all.near.tmp','wb')); import os; os.makedirs('build/beam/m',exist_ok=True); os.replace('build/beam/zz_all.near.tmp','build/beam/m/all.near')
