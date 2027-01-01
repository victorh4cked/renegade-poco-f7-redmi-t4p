import sys
import xml.etree.ElementTree as ET
def u(d,p,n=4):return int.from_bytes(d[p:p+n],'little')
if not sys.argv[1:]: raise SystemExit('Usage: python tools/inspect_iso.py FILE.iso')
for p in sys.argv[1:]:
 base=fs=None
 f=open(p,'rb')
 def block(n):f.seek(n*2048);return f.read(2048)
 a=block(256)
 for j in range(u(a,20),u(a,20)+15):
  d=block(j)
  if u(d,0,2)==5:base=u(d,188)
  if u(d,0,2)==6:fs=u(d,252)
 root=u(block(base+fs),404)
 print(p,base,fs,root)
 def read(entry,offset=0,size=1048576):
  d=block(base+entry)
  if u(d,0,2)!=261:raise ValueError('file entry')
  mode=u(d,34,2)&7
  start=176+u(d,168)
  size=min(size,max(0,u(d,56,8)-offset))
  if mode==3:return d[start+offset:start+offset+size]
  if mode!=0:raise ValueError('expected short descriptors')
  out=b''
  for k in range(start,min(len(d)-7,start+u(d,172)),8):
   n=u(d,k)
   if n>=1<<30:raise ValueError('unsupported extent')
   if offset>=n:offset-=n;continue
   f.seek((base+u(d,k+4))*2048+offset)
   out+=f.read(min(size-len(out),n-offset))
   offset=0
   if len(out)==size:break
  if len(out)!=size:raise ValueError('short read')
  return out
 def ls(entry):
  d=read(entry)
  i=0
  files={}
  while i+38<=len(d) and u(d,i,2)==257:
   n=d[i+19]
   j=i+38+u(d,i+36,2)
   if n and not d[i+18]&12:
    name=d[j+1:j+n].decode({8:'latin1',16:'utf-16be'}[d[j]])
    files[name.lower()]=u(d,i+24)
   i=(j+n+3)&~3
  return files
 top=ls(root)
 pe=read(ls(ls(top['efi'])['boot'])['bootaa64.efi'],0,4096)
 pos=u(pe,60)
 if pe[pos:pos+4]!=b'PE\0\0':raise ValueError('PE')
 print('EFI machine',hex(u(pe,pos+4,2)))
 for name,entry in ls(top['sources']).items():
  if name not in ('install.wim','boot.wim','install.esd'):continue
  h=read(entry,0,208)
  length=u(h,72,8)&((1<<56)-1)
  if h[:5]!=b'MSWIM' or length>4194304:raise ValueError('WIM')
  xml=ET.fromstring(read(entry,u(h,80,8),length).decode('utf-16').rstrip('\0'))
  images=xml.findall('IMAGE')
  print(name,len(images),sorted(set(tuple(x.findtext('WINDOWS/'+key,'?') for key in ('ARCH','VERSION/BUILD','VERSION/SPBUILD','LANGUAGES/DEFAULT')) for x in images)))
  print([x.findtext('NAME') for x in images])
 f.close()
