import sys,subprocess,os
def err(z,fl=['-O2']):
    p='build/try/qx_e.cpp'; open(p,'w').write(z); B='tools/ppu-gcc/'
    r=subprocess.run([B+'bin/ppu-lv2-g++','-Iinclude']+fl+['-c','-o','/dev/null',p],capture_output=True,text=True); os.remove(p); return [l for l in r.stderr.split('\n') if 'error' in l][:6]
