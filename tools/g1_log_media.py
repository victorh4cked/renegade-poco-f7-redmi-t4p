"""Offline metadata only. No device or firmware access."""
import re
import struct


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


SLOT=0x4000
FIRST=0x1000
MARKERS=(b'PWR key S2',b'Resin S2',b'PWR & Resin S2',b'WDog S2',b'keypad S3',
         b'PBS_NACK S3',b'FAULT WD TO S3',b'FAULT_N S3',b'Enter PBL EDL USB',
         b'Enter PBL EDL PCIe')
EVENT=re.compile(rb'\b(?:'+b'|'.join(map(re.escape,MARKERS))+
                 rb'|TCSR reg value 0x(?:10|20|30)'
                 rb'|s3_reset_reason: 0x[0-9A-Fa-f]{2}'
                 rb'|Warm reset count:0x[0-9A-Fa-f]{1,8})\b')


def metadata(data):
    """Conservative subset of the inferred format. Never emit arbitrary log lines."""
    require(len(data)>=FIRST+SLOT,'short image')
    magic,version,base,seq,size,current,total=struct.unpack_from('<4s6I',data)
    require((magic,version,base,size,total)==(b'IMTL',1,FIRST,SLOT,len(data)),'header')
    require(base<=current<=total-size and (current-base)%size==0,'slot offset')
    result=[]
    for pos in range(base,total-size+1,size):
        record=data[pos:pos+size]
        prefix=re.match(rb'\r\nLOG_START-([0-9]{10})\r\n',record)
        if prefix:
            number=int(prefix[1])
            events=tuple(m[0].decode('ascii') for m in EVENT.finditer(record,24))
            result.append((pos,number,pos==current and number==seq,events))
    return result
