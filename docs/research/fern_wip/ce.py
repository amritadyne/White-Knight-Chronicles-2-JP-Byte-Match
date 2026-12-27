# ce.err(src, addr): first compile errors of a candidate
import bat,subprocess
def err(src,a):
    open('build/try/ce.cpp','w').write(bat.PRE+src+'\n// as ._Z1f %s\n'%a)
    r=subprocess.run(['python3','tools/try.py','build/try/ce.cpp','-O2'],capture_output=True,text=True); print('\n'.join([l[:200] for l in (r.stdout+r.stderr).split('\n') if 'error' in l][:4]) or 'ok')
