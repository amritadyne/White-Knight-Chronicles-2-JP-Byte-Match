# pdis.py ADDR [RELAY]: listing after unpeeled_tests (and relayout)
import sys,struct,subprocess; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lab,lift; lab.init(); W=lab.W
a=int(sys.argv[1],16); z=W['F'][a]; w=struct.unpack(f'>{z//4}I',W['o'].read(a,z)); u=lift.unpeeled_tests(w)
if len(sys.argv)>2: u=lift.relayout(u)
if not u: print('None'); sys.exit()
open('/tmp/pd.bin','wb').write(struct.pack(f'>{len(u)}I',*u))
import glob
od=['tools/ppu-gcc/bin/ppu-lv2-objdump']
r=subprocess.run([od[0],'-D','-b','binary','-m','powerpc:common64','-EB','/tmp/pd.bin'],capture_output=True,text=True).stdout
print(';'.join(' '.join(l.split('\t')[0:1]+l.split('\t')[2:]).replace(':','').strip() for l in r.split('\n') if '\t' in l))
