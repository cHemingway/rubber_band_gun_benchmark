import sys,re,subprocess,collections,math,os
def run(stl,extra=[]):
    g=f'/tmp/p_{os.path.basename(stl)}_{os.getpid()}.gcode'
    subprocess.run(['prusa-slicer','-g','--load','/opt/slicer/mini.ini','--load','/app/work/print.ini',*extra,'-o',g,stl],capture_output=True)
    T=collections.Counter(); L=collections.Counter(); x=y=z=0;f=1000;t='-'
    for l in open(g):
        if l.startswith(';TYPE:'): t=l[6:].strip(); continue
        if l[:2]=='G1' or l[:2]=='G0':
            d=dict((a,float(b)) for a,b in re.findall(r'([XYZEF])(-?[\d.]+)',l.split(';')[0]))
            f=d.get('F',f); nx,ny,nz=d.get('X',x),d.get('Y',y),d.get('Z',z)
            s=math.dist((x,y,z),(nx,ny,nz)); ext=d.get('E',0)>0 and s>0
            k=t if ext else ('travel' if s else 'retract'); s2=s or abs(d.get('E',0))
            T[k]+=s2/(f/60); L[k]+=s2; x,y,z=nx,ny,nz
    os.remove(g); print(os.path.basename(stl),{k:(round(v/60,1),round(L[k]/1000,1)) for k,v in T.most_common()})
run(sys.argv[1])
