from dt75 import *
import glob
def ck(f):
    fl=HK if 'hkok' in f else []
    p=f'build/try/ck_{f[-12:]}'; open(p,'w').write(open(f).read())
    r=subprocess.run(['python3','tools/try.py',p]+fl,capture_output=True,text=True); o=r.stdout+r.stderr
    if 'MATCH' not in o: print('no',f[-12:],o[:200])
from concurrent.futures import ThreadPoolExecutor
if __name__=='__main__':
    fs=glob.glob(os.environ['S']+'/hkok/*.cpp')+[f for f in glob.glob(OK+'*.cpp') if 'wkc2_lock' in open(f).read()]
    print(len(fs)); list(ThreadPoolExecutor(4).map(ck,fs))
