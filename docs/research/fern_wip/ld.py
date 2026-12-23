import os,sys,subprocess; a=sys.argv[2:]; n=int(sys.argv[1]); sys.argv=['x']; exec(open(os.environ['S']+'/tf.py').read().split('for w in sys.argv')[0])
for w in a:
    v=beam._lifted(int(w,16))[1][0]; x=file_text([],v[3],[(int(w,16),v[1],v[2])]); open('build/try/ke/ld.cpp','w').write(x)
    i=x.index('extern "C" {'); print('==',w); print('\n'.join(l for l in x[i+13:].split('\n') if l.strip() and 'pad_' not in l and 'noinline' not in l and not l.startswith('struct') and l!='};')[-3500:])
    q=subprocess.run(['python3','tools/try.py','build/try/ke/ld.cpp','-d'],capture_output=True,text=True).stdout
    print('\n'.join([l[:108] for l in q.split('\n') if l[:1] in '!~'][:n]))
