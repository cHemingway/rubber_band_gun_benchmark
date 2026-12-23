import solidcraft as sc,sys,os,base64
f,out,view=sys.argv[1:4]; hide=sys.argv[4].split(',') if len(sys.argv)>4 and sys.argv[4] else []
with sc.session() as d:
    d.cmd.doc.open(path=os.path.abspath(f))
    r=d.tool_call('screenshot',dict(view=view,width=1300,height=850,grid=False,axes=False,path=os.path.abspath(out),**({'hide':hide} if hide else {})),{})
