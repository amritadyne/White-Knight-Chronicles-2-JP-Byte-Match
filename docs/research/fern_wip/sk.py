# sk.py ADDR: disassembly without the inlined cache lookups
import sys,subprocess
L=[l[:44].strip() for l in subprocess.run(['bash','/tmp/claude-0/s/551377546439/scratchpad/dis.sh',sys.argv[1]],capture_output=True,text=True).stdout.split('\n')[1:] if l]
L=[l.split('#')[0].replace('cr7,','').replace('0x','') for l in L]; L=[' '.join(l.split()) for l in L]
out=[];i=0
while i<len(L):
    l=L[i]
    if ' lhz ' in l and l.endswith('4(r29)') or (' lhz ' in l and ',4(r' in l and any('rlwinm' in x and ',4,0,27' in x for x in L[i-12:i])):
        j=i
        while j<len(L) and not ('addi r' in L[j] and L[j].endswith(',-12') and any('rlwinm' in x and ',1,0,30' in x for x in L[j-14:j]) and any(' lwz ' in x and ',16(r' in x for x in L[j-14:j]) and j-i>15) and j-i<90: j+=1
        if j-i<90: out.append(l+' <FIND>'); i=j; continue
    if 'cmpwi r10,0' in l and i+3<len(L) and ' ble ' in L[i+1] and L[i+2].endswith(',-1'):
        j=i
        while not L[j].split()[1]=='b' and j-i<45: j+=1
        out.append('<BACK>'); i=j+1; continue
    if any(x in l for x in (' nop','ld r2,40')): i+=1; continue
    out.append(l); i+=1
W=5
for k in range(0,len(out),W): print(' | '.join('%-30s'%x for x in out[k:k+W]))
