
from elf_tools.libelf import ElfFile

yaml_data = """
      - [0x10B50, c, libultra/ai/aigetlen]
      - [0x10B60, c, libultra/ai/aisetfreq]
      - [0x10C60, c, libultra/ai/aisetnextbuf]
      - [0x10D00, c, libultra/audio/bnkf]
      - [0x10FC0, c, libultra/audio/sl]
      - [0x11070, c, libultra/audio/heapinit]
      - [0x110B0, c, libultra/audio/heapalloc]
      - [0x11100, c, libultra/audio/sndplayer]
      - [0x11810, c, libultra/audio/sndpallocate]
      - [0x11900, c, libultra/audio/sndpsetsound]
      - [0x11910, c, libultra/audio/sndpplay]
      - [0x11970, c, libultra/audio/sndpgetstate]
      - [0x11990, c, libultra/audio/sndpsetpitch]
      - [0x119E0, c, libultra/audio/sndpsetvol]
      - [0x11A30, c, libultra/audio/synthesizer]
      - [0x120A0, c, libultra/audio/syndelete]
      - [0x120B0, c, libultra/audio/synaddplayer]
      - [0x12100, c, libultra/audio/synfreevoice]
      - [0x121A0, c, libultra/audio/synallocvoice]
      - [0x12390, c, libultra/audio/synstopvoice]
      - [0x12410, c, libultra/audio/synstartvoice]
      - [0x124B0, c, libultra/audio/synsetpitch]
      - [0x12540, c, libultra/audio/synsetvol]
      - [0x12600, c, libultra/audio/synsetfxmix]
      - [0x126A0, c, libultra/audio/synsetpan]
      - [0x12730, c, libultra/audio/synallocfx]
      - [0x127D0, hasm, libultra/cache/writebackdcache]
      - [0x12850, c, libultra/cont/contreaddata]
      - [0x12AD0, c, libultra/cont/controller]
      - [0x12EA0, c, libultra/convert/virtualtophysical]
      - [0x12F10, hasm, libultra/libc/bcmp]
      - [0x13020, hasm, libultra/libc/bcopy]
      - [0x13340, hasm, libultra/libc/bzero]
      - [0x133E0, c, libultra/libc/string]
      - [0x13460, c, libultra/libc/sprintf]
      - [0x134F0, c, libultra/message/createmesgqueue]
      - [0x13520, c, libultra/message/recvmesg]
      - [0x13640, c, libultra/message/sendmesg]
      - [0x13770, c, libultra/message/seteventmesg]
      - [0x13820, c, libultra/reg/_getcount]
      - [0x13900, c, libultra/sched/sched]
      - [0x142A0, c, libultra/si/sirawdma]
      - [0x14380, c, libultra/si/siacs]
      - [0x14440, c, libultra/thread/createthread]
      - [0x14510, c, libultra/thread/setthreadpri]
      - [0x145E0, c, libultra/thread/startthread]
      - [0x146F0, c, libultra/thread/thread]
      - [0x14730, c, libultra/time/gettime]
      - [0x147C0, c, libultra/time/settimer]
      - [0x148F0, c, libultra/time/timerintr]
      - [0x14C00, hasm, libultra/tlb/probetlb]
      - [0x14CC0, c, libultra/vi/vigetcurrframebuf]
      - [0x14D00, c, libultra/vi/vigetnextframebuf]
      - [0x14D40, c, libultra/vi/vigetmode]
      - [0x14D80, c, libultra/vi/vigetstat]
      - [0x14D90, c, libultra/vi/vimgr]
      - [0x15090, c, libultra/vi/visetevent]
      - [0x150F0, c, libultra/vi/visetmode]
      - [0x15170, c, libultra/vi/visetspecial]
      - [0x152F0, c, libultra/vi/viswapbuf]
      - [0x15340, c, libultra/vi/viswapcontext]
      - [0x15650, c, libultra/vi/viblack]
      - [0x156B0, hasm, libultra/exception/exceptasm]
      - [0x16180, hasm, libultra/exception/interrupt]
      - [0x16210, hasm, libultra/exception/setintmask]
      - [0x162C0, c, libultra/pi/pimgr]
      - [0x16440, c, libultra/pi/epirawdma]
      - [0x16800, c, libultra/pi/devmgr]
      - [0x16CA0, c, libultra/pi/piacs]
      - [0x16D60, c, libultra/bb/card/cardstatus]
      - [0x16F20, c, libultra/bb/card/cardprobe]
      - [0x17040, c, libultra/bb/misc/power]
      - [0x17070, c, libultra/bb/misc/rtc]
      - [0x17750, c, libultra/bb/misc/udelay]
      - [0x17800, c, libultra/bb/misc/state]
      - [0x185C0, c, libultra/bb/misc/sign]
      - [0x18ED0, c, libultra/bb/fs/fscreate]
      - [0x19280, c, libultra/bb/fs/fsinit]
      - [0x19A50, c, libultra/bb/fs/fsopen]
      - [0x19B00, c, libultra/bb/fs/fsdelete]
      - [0x19C30, c, libultra/bb/fs/fsclose]
      - [0x19CB0, c, libultra/bb/fs/fsread]
      - [0x19E60, c, libultra/bb/fs/fswrite]
      - [0x1A290, c, libultra/bb/fs/fsstat]
      - [0x1A3B0, c, libultra/bb/fs/fssync]
      - [0x1A5E0, c, libultra/bb/fs/fsrename]
      - [0x1A780, c, libultra/bb/fs/fsrepair]
      - [0x1AA50, hasm, libultra/bb/sk/skapi]
      - [0x1ACA0, c, libultra/bb/atb/atb]
      - [0x1AEB0, c, libultra/bb/sa/launch]
      - [0x1BA90, c, libultra/bb/sa/cert]
      - [0x1BE40, c, libultra/bb/sa/rl]
      - [0x1C120, c, libultra/bb/sa/meta]
      - [0x1D180, c, libultra/bb/sa/common]
      - [0x1D1B0, c, libultra/bb/sa/memcmp]
      - [0x1D1F0, c, libultra/bb/sa/strcmp]
      - [0x1D260, c, libultra/bb/sa/strncmp]
      - [0x1D2E0, c, libultra/pfs/contpfs]
      - [0x1DC30, c, libultra/pfs/contramread]
      - [0x1DCF0, c, libultra/pfs/contramwrite]
      - [0x1DE70, c, libultra/system/initialize]
      - [0x1E300, c, libultra/ai/ai]
      - [0x1E330, c, libultra/audio/drvrNew]
      - [0x1EAE0, c, libultra/audio/load]
      - [0x1F570, c, libultra/audio/auxbus]
      - [0x1F680, c, libultra/audio/env]
      - [0x201F0, c, libultra/audio/event]
      - [0x20530, c, libultra/audio/filter]
      - [0x20550, c, libultra/audio/mainbus]
      - [0x206C0, c, libultra/audio/resample]
      - [0x20960, c, libultra/audio/reverb]
      - [0x214D0, c, libultra/audio/save]
      - [0x215B0, c, libultra/audio/copy]
      - [0x215E0, hasm, libultra/cache/invaldcache]
      - [0x21690, hasm, libultra/cache/invalicache]
      - [0x21710, hasm, libultra/cache/writebackdcacheall]
      - [0x21740, c, libultra/libc/xprintf]
      - [0x22120, c, libultra/rdp/dpsetnextbuf]
      - [0x221C0, hasm, libultra/reg/getcause]
      - [0x221D0, hasm, libultra/reg/getsr]
      - [0x221E0, hasm, libultra/reg/setfpccsr]
      - [0x221F0, hasm, libultra/reg/setsr]
      - [0x22200, hasm, libultra/reg/setwatchlo]
      - [0x22210, c, libultra/reg/_setcompare]
      - [0x222A0, c, libultra/rsp/sptask]
      - [0x224B0, c, libultra/rsp/sptaskyield]
      - [0x224D0, c, libultra/rsp/sptaskyielded]
      - [0x22520, c, libultra/si/sirawread]
      - [0x22570, c, libultra/si/sirawwrite]
      - [0x225C0, c, libultra/thread/destroythread]
      - [0x226A0, c, libultra/thread/getthreadpri]
      - [0x226C0, c, libultra/thread/yieldthread]
      - [0x22710, hasm, libultra/tlb/maptlbrdb]
      - [0x22770, hasm, libultra/tlb/unmaptlball]
      - [0x227C0, c, libultra/vi/vi]
      - [0x228C0, c, libultra/vi/vigetcurrcontext]
      - [0x228D0, c, libultra/exception/setglobalintmask]
      - [0x22910, c, libultra/exception/resetglobalintmask]
      - [0x22960, c, libultra/pi/pirawdma]
      - [0x22A40, c, libultra/pi/epirawread]
      - [0x22BC0, c, libultra/pi/epirawwrite]
      - [0x22D40, c, libultra/pi/epiread]
      - [0x22DA0, c, libultra/pi/cartrominit]
      - [0x22F00, c, libultra/bb/card/cardinit]
      - [0x23230, c, libultra/bb/card/cardmgr]
      - [0x23380, c, libultra/bb/card/cardread]
      - [0x235F0, c, libultra/bb/card/cardwrite]
      - [0x23C80, c, libultra/bb/card/cardid]
      - [0x23D40, c, libultra/bb/card/carderase]
      - [0x24040, c, libultra/bb/misc/execfile]
      - [0x24610, c, libultra/bb/misc/auxdata]
      - [0x24C50, c, libultra/bb/fs/fsshuffle]
      - [0x25090, c, libultra/pfs/pfsselectbank]
      - [0x25100, c, libultra/libc/xlitob]
      - [0x25330, c, libultra/libc/xldtob]
      - [0x25D30, c, libultra/rdp/dp]
      - [0x25D60, c, libultra/rsp/sp]
      - [0x25D90, c, libultra/rsp/spgetstat]
      - [0x25DA0, c, libultra/rsp/spsetstat]
      - [0x25DB0, c, libultra/rsp/spsetpc]
      - [0x25DE0, c, libultra/rsp/sprawdma]
      - [0x25E70, c, libultra/si/si]
      - [0x25EA0, c, libultra/pi/epidma]
      - [0x25F40, c, libultra/pi/epilinkhandle]
      - [0x25F90, c, libultra/libc/ldiv]
      - [0x26150, c, libultra/message/jammesg]
      - [0x26280, c, libultra/pi/pigetcmdq]
      - [0x262B0, c, libgcc/_divdi3]
      - [0x26890, c, libgcc/_udivdi3]
      - [0x26E00, c, libgcc/_umoddi3]
      - [0x27310, c, libcrypto/sha1]
      - [0x277C0, c, libcrypto/bb_nn]
      - [0x28920, c, libcrypto/poly_math]
      - [0x29C50, c, libz/gzip]
      - [0x29D30, c, libz/inflate]
      - [0x2B6F0, c, libz/inftrees]
      - [0x2BC30, c, libz/zutil]
      - [0x2BC80, c, libz/adler32]
      - [0x2BE60, c, libz/inffast]
"""

lines = yaml_data.split("\n")[1:-1]

with open("1106_sa2.bin", "rb") as infile:
    sa2 = infile.read()

DATA_START_IDX = 0xD1AB0
RODATA_START_IDX = 0xD32D0

for i,line in enumerate(lines):
    offset, segtype, path = line.rstrip().strip()[3:-1].split(", ")
    lib = path.split("/")[0]
    fname = path.split("/")[-1]

    offset = int(offset,16)

    # print(hex(offset),segtype,path,fname)

    # print(lib)

    with open(f"../flib_objects/{fname}.o", "rb") as infile:
        elf = ElfFile(infile.read())

    text_sect = elf.find_section_by_name(".text")
    data_sect = elf.find_section_by_name(".data")
    rodata_sect = elf.find_section_by_name(".rodata")

    if data_sect is not None and data_sect.sh_size != 0:
        print("data",f"0x{data_sect.sh_size:03X}",fname)

        ind = DATA_START_IDX + sa2[DATA_START_IDX:].find(data_sect.data)
        if ind != -1:
            print(hex(ind))
            DATA_START_IDX += (data_sect.sh_size + 15) & ~15

    if rodata_sect is not None and rodata_sect.sh_size != 0:
        print("rodata",f"0x{rodata_sect.sh_size:03X}",fname)

        ind = RODATA_START_IDX + sa2[RODATA_START_IDX:].find(rodata_sect.data)
        if ind != -1:
            print(hex(ind))
            RODATA_START_IDX += (data_sect.sh_size + 15) & ~15

    # print(hex(offset+text_sect.sh_size).upper().replace("0X", "0x"), lines[i + 1])
    # if hex(offset+text_sect.sh_size).upper().replace("0X", "0x") not in lines[i + 1]:
    #     print("different!")
