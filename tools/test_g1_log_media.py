import struct
import unittest
import g1_log_media as log


def sample():
    buf=bytearray(log.FIRST+2*log.SLOT+512)
    struct.pack_into('<4s6I',buf,0,b'IMTL',1,log.FIRST,9,log.SLOT,log.FIRST,len(buf))
    for i,body in enumerate((b'PWR & Resin S2 private text TCSR reg value 0x20',
                             b'keypad S3 TCSR reg value 0x100')):
        row=b'\r\nLOG_START-%010d\r\n'%(9-i)+body
        start=log.FIRST+i*log.SLOT
        buf[start:start+len(row)]=row
    return buf


class LogMedia(unittest.TestCase):
    def test_only_known_markers(self):
        self.assertEqual(log.metadata(sample()),[
            (4096,9,True,('PWR & Resin S2','TCSR reg value 0x20')),
            (20480,8,False,('keypad S3',))])

    def test_torn_or_stale(self):
        buf=sample()
        buf[12]=8
        self.assertFalse(any(row[2] for row in log.metadata(buf)))
        buf[log.FIRST]=0
        self.assertEqual(len(log.metadata(buf)),1)

    def test_numeric_history_and_order(self):
        body=(b's3_reset_reason: 0x00 Warm reset count:0x1 TCSR reg value 0x30 '
              b's3_reset_reason: 0x0A private TCSR reg value 0x30 '
              b's3_reset_reason: 0x123 Warm reset count:0x123456789 '
              b'WDog S20 TCSR reg value 0x100')
        buf=sample()
        start=log.FIRST+24
        buf[start:start+len(body)]=body
        self.assertEqual(log.metadata(buf)[0][3],(
            's3_reset_reason: 0x00','Warm reset count:0x1','TCSR reg value 0x30',
            's3_reset_reason: 0x0A','TCSR reg value 0x30'))

    def test_reject_bad_layout(self):
        for pos in (0,4,8,16,20,24):
            buf=sample()
            buf[pos]^=1
            with self.subTest(pos=pos),self.assertRaises(ValueError):
                log.metadata(buf)
        for short in (b'',sample()[:-1]):
            with self.assertRaises(ValueError):
                log.metadata(short)
