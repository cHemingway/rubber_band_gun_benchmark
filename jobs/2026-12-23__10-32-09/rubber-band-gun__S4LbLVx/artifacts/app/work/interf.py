import solidcraft as sc,sys,os
with sc.session() as d:
    d.cmd.doc.open(path=os.path.abspath(sys.argv[1])); r=d.cmd.inspect.interference()
    print('INTERFERENCE checked',r['checked'],'unchecked',r.get('unchecked'),[(i['a'],i['b'],round(i['volume_mm3'],2)) for i in r['interferences']])
