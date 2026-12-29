import re,os
os.makedirs('build/try/sib',exist_ok=True)
def fnsrc(path,b):
    s=open(path).read(); m=re.search(r'flags',path)
    return s
def ext(path,b,keep=None):
    """declarations + the function b of a generated file, as a template"""
    s=open(path).read(); s=re.sub(r'^//.*\n','',s,flags=re.M).replace('#include "wkc2.h"\n','').replace('extern "C" {\n','',1); s=s.rstrip().rstrip('}').rstrip()
    return s
def out(a,s,b,reps,flags=''):
    for x in reps:
        assert x[0] in s,(a,x[0]); s=s.replace(x[0],x[1],*(x[2:]))
    s=s.replace(b,'@A').replace('extern "C" {','')
    s='// for: %s\n%s//BODY\n// game\n#include "wkc2.h"\nextern "C" {\n%s\n}\n'%(a,('// flags: %s\n'%flags if flags else ''),s)
    open('build/try/sib/%s.cpp'%a,'w').write(s)

P='src/perm/'
s=ext(P+'auto_0046f698_0_004705b4.cpp','004705b4')
i=s.index('extern char g_004705b4_0'); head='int fn_00038f84(void*);\nint fn_00038fc0(void*, void*, int);\nint fn_0003928c(void*, void*);\nint fn_000394a4(void*, void*);\nint fn_00039a08(void*);\nint fn_0037a360(void*);\nvoid* fn_0037a3c4(void*, int);'
import subprocess
def toc(a): return [x for x in re.findall(r'toc r\d+ = ([0-9a-f]{8})',subprocess.run(['bash','build/heron/L.sh',a],capture_output=True,text=True).stdout)]
for a,st,o in (('00470340','0046ffe0',440),('00470770','0046ff64',220)):
    T=toc(a); t=head+'\nstatic void __attribute__((noinline)) stub_%s(void* p0) { __asm__ volatile ("" : : "r"(p0)); }\n'%st+s[i:]
    out(a,t,'004705b4',[('g_004705b4_0','g_'+T[0]),('g_004705b4_1','g_'+T[1]),('stub_0046fee8','stub_'+st),('char pad_1c[4];','char pad_1c[%d];'%(4+o)),('+ 36)','+ %d)'%(36+o)),('+ 108)','+ %d)'%(108+o)),('+ 180)','+ %d)'%(180+o))])
s=ext(P+'auto_002e3da4_1_002f03d0.cpp','002f03d0')
L=s[s.rindex('struct unk_002f03d0_a0 {'):]; st='\n'.join(re.findall(r'^static .*$',s,re.M))+'\n'
for a,k,n in (('002f0630',4000,311),('002f0760',3800,309)):
    asm=subprocess.run(['bash','build/heron/L.sh',a],capture_output=True,text=True).stdout; r=0; q=L.replace('(333)','(%d)'%n).replace('(6200)','(%d)'%k).replace('(1018)','(1008)')
    for l in asm.splitlines():
        m=re.search(r'li r3,(\d+)',l); 
        if m: r=m.group(1)
        m=re.search(r'bl fn_([0-9a-f]{8}) L',l)
        if m: q=re.sub(r'(stub_%s\(\(int\)\()\d+'%m.group(1),lambda x:x.group(1)+r,q)
    out(a,st+q,'002f03d0',[])
for a,o in (('00956bfc',None),):
    s=ext(P+'auto_00956634_0_00956c58.cpp','00956c58'); out(a,s,'00956c58',[('FIELD(u32, v1, 0)','FIELD(u32, v1, 12)')])
s=ext(P+'auto_005a3ac8_0_005a3b68.cpp','005a3b68'); out('005a3b10',s,'005a3b68',[('char pad[20]','char pad[@{564@|568@|560@}]')])
s=ext(P+'auto_0056ef14_0_0056efdc.cpp','0056efdc'); out('0056f030',s,'0056efdc',[('(u8)(l.f_1)','(u8)(l.f_0)'),('    char pad_0[1];\n    u8 f_1;','    u8 f_0;\n    u8 f_1;')])
b=open('build/try/sib/0056f030.cpp').read(); open('build/try/sib/0056f030.cpp','w').write(b.replace('(void*)((&l)), (void*)','(void*)((&l.f_0)), (void*)'))
s=ext(P+'CLogicStoneManager_CMyMQEx_2_0_005cd418.cpp','005cd418')
for n,a in enumerate(('005cd474','005cd4d0','005cd52c')):
    out(a,s,'005cd418',[('extern unk_005cd418_g1cd4 g_005cd418_0;','extern unk_005cd418_g1cd4 g_011b63d8[];'),('((&g_005cd418_0))','(&g_011b63d8[%d])'%(n+1))])
s=ext(P+'CGDDCharaStatusGuest_0_0039895c.cpp','00399694'); j=s.index('struct aa_00399694_0'); s=s[j:]
for a,x,y in (('00399020',84-4,4),('003993ac',96,6),('00399520',96,12)):
    out(a,s,'00399694',[('char p0[110]; struct { char p1[4]; u16 x[1]; } s;','char p0[%d]; struct { char p1[%d]; u16 x[1]; } s;'%(x,y))])
s=ext('src/game/flags/b30_O2_fno_schedule_insns_CMenu_MainMenu_Statue_0_00674e9c.cpp','00674e9c')
for a,st,o in (('008828b4','00882844',544),('00889948','008898d8',604)):
    out(a,s,'00674e9c',[('pad_0[100]','pad_0[104]'),('stub_00674e5c','stub_'+st),('pad_6c[96]','pad_6c[%d]'%(o-112)),('(14)','(10)')],'-O2 -fno-schedule-insns')
s=ext('src/game/flags/fn_0032b4f0.cpp','0032b4f0')
out('00424a08',s,'0032b4f0',[('stub_0032b4c4','stub_004249d8'),('stub_0032b4d4','stub_004249a8')],[f for f in open('config/flags.txt') if 'fn_0032b4f0.' in f][0].split(None,1)[1].strip())
s=ext(P+'CMenu_MainMenu_ChatFilter_2.cpp','005e6974'); print(len(s))
s=ext(P+'CMenu_GeoNet_GuildTop_2_0_007984e8.cpp','007984e8'); print(len(s))
