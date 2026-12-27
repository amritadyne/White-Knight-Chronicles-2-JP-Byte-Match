from lv import *
import pickle
def keep(T,R,fl=H.FLAGS):
    for f,k,ex in R:
        if ex is True:
            p='/tmp/claude-0/s/551377546439/scratchpad/hand/%s.cpp'%k[0]
            if not __import__('os').path.exists(p): open(p,'w').write(T[k]+'// as %s %s\n// flags: %s\n'%(H.SYMBOL,k[0],fl)); print('SAVED',k)
if __name__=='__main__':
    for n in ('lv10.py.pk','lv9.pk'):
        T=pickle.load(open('/tmp/claude-0/s/551377546439/scratchpad/'+n,'rb')); keep(T,score(T))
