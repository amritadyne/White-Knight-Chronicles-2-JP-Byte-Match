import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
b=open(S+'/w41.cpp').read(); w=open(S+'/w42.cpp').read()
import re
print([l[:300] for l in b.split('\n') if 'flush() {' in l or 'fail() const' in l][:3])
