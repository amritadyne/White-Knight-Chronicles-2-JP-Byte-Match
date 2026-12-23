# cdiff.py ADDR FORM...: diff of the best result of the chain
import sys; sys.path.insert(0,'tools'); sys.argv=[sys.argv[0]]+sys.argv[1:]
exec(open('/tmp/claude-0/s/551377546439/scratchpad/chain.py').read().replace("if '-p' in","if 0 and '-p' in"))
import pickle; from pathlib import Path
pickle.dump({A:(sc[0][0],('x',*cur[0]))},open('build/beam/m/one.near','wb')); Path('build/beam/m/one.txt').touch(); beam.show(Path('build/beam/m/one.txt'),['%08x'%A])
