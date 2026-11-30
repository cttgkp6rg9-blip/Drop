# Génère planning.html (calendrier) à partir de planning.tpl.html
import datetime as d, pathlib
here=pathlib.Path(__file__).parent
start=d.date(2026,12,7); first=d.date(2026,12,11); last=d.date(2026,12,31)
cells=[]
for k in range(28):
    x=start+d.timedelta(days=k)
    if x.day==1 or k==0 or x==first: pass
    on=first<=x<=last
    cls='day'+('' if on else ' off')+(' we' if x.weekday()>=5 else '')
    lab=f'<span class="mo">{"janv." if x.month==1 else ""}</span>' if x.month==1 and x.day==1 else ''
    tag='<em>Noël</em>' if (x.month,x.day)==(12,25) else ''
    slots=''.join(f'<i>{h}</i>' for h in ('10h30','14h30','18h')) if on else ''
    cells.append(f'<div class="{cls}"><b>{x.day}</b>{lab}{tag}<div class="sl">{slots}</div></div>')
tpl=(here/'planning.tpl.html').read_text()
(here/'planning.html').write_text(tpl.replace('{{CELLS}}','\n      '.join(cells)))
