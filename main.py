import glob,re
q,=glob.glob('/input/*')
open('/output/'+q[7:-2]+'out','w').write(str(sum(map(int,re.findall('took=(\d+)ms',open(q).read())))))