import datetime as d
J=['Lun.','Mar.','Mer.','Jeu.','Ven.','Sam.','Dim.']
rows=[]
for i in range(11,32):
    x=d.date(2026,12,i); wd=x.weekday()
    tag='<em>Noël</em>' if i==25 else ''
    cls=' class="we"' if wd>=5 else ''
    sep=' sep' if wd==0 and i!=11 else ''
    rows.append(f'<tr{cls} data-w="{wd}"><td class="d{sep}"><span class="j">{J[wd]}</span><span class="n">{i}</span>{tag}</td>'+''.join('<td class="s"><i></i></td>' for _ in range(3))+'</tr>')
html=open('./planning.tpl.html').read().replace('{{ROWS}}','\n'.join(rows))
open('./planning.html','w').write(html)
