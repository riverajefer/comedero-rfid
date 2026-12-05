# Mini librería para dibujar esquemas eléctricos en SVG.
import html
C={'12v':'#d1342b','5v':'#e07800','5vrf':'#c25e00','3v3':'#b58900','gnd':'currentColor',
   'sig':'#2f6fd6','i2c':'#16a05a','mot':'#a23fb8','ant':'#7a6a58'}
NETNAME={'12v':'+12V','5v':'+5V','5vrf':'+5V_RF','3v3':'+3V3'}
FONT='font-family="Schibsted Grotesk,system-ui,sans-serif"'
class S:
    def __init__(s,w,h,title):
        s.w,s.h,s.title=w,h,title; s.o=[]
    def add(s,x): s.o.append(x)
    def text(s,x,y,t,size=13,anchor='start',weight=400,color='currentColor',italic=False):
        st=' font-style="italic"' if italic else ''
        s.add(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{color}"{st}>{html.escape(t)}</text>')
    def wire(s,pts,net='sig',w=2.2,dash=False):
        c=C[net]; d=' stroke-dasharray="6 4"' if dash else ''
        p=' '.join(f'{x},{y}' for x,y in pts)
        s.add(f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{d}/>')
    def dot(s,x,y,net='sig'): s.add(f'<circle cx="{x}" cy="{y}" r="3.6" fill="{C[net]}"/>')
    def comp(s,x,y,w,name,sub='',L=(),R=(),pitch=26,top=40,minh=0):
        n=max(len(L),len(R)); h=max(top+n*pitch-6,minh)
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.6"/>')
        s.text(x+w/2,y+18,name,14,'middle',700)
        if sub: s.text(x+w/2,y+33,sub,11,'middle',color='currentColor')
        P={}
        for i,l in enumerate(L):
            py=y+top+8+i*pitch; s.add(f'<line x1="{x-10}" y1="{py}" x2="{x}" y2="{py}" stroke="currentColor" stroke-width="1.6"/>')
            s.text(x+7,py+4,l,12); P[l]=(x-10,py)
        for i,l in enumerate(R):
            py=y+top+8+i*pitch; s.add(f'<line x1="{x+w}" y1="{py}" x2="{x+w+10}" y2="{py}" stroke="currentColor" stroke-width="1.6"/>')
            s.text(x+w-7,py+4,l,12,'end'); P[l]=(x+w+10,py)
        return P
    def res(s,x1,y1,x2,y2,label,net='sig',lab_side=1):
        # resistor centered between two points (horizontal or vertical)
        mx,my=(x1+x2)/2,(y1+y2)/2
        if y1==y2:
            s.wire([(x1,y1),(mx-16,my)],net); s.wire([(mx+16,my),(x2,y2)],net)
            s.add(f'<rect x="{mx-16}" y="{my-6}" width="32" height="12" fill="none" stroke="currentColor" stroke-width="1.6"/>')
            s.text(mx,my-11 if lab_side>0 else my+21,label,11,'middle',600)
        else:
            s.wire([(x1,y1),(mx,my-16)],net); s.wire([(mx,my+16),(x2,y2)],net)
            s.add(f'<rect x="{mx-6}" y="{my-16}" width="12" height="32" fill="none" stroke="currentColor" stroke-width="1.6"/>')
            s.text(mx+11 if lab_side>0 else mx-11,my+4,label,11,'start' if lab_side>0 else 'end',600)
    def cap(s,x,y,label,net='5v',polar=False,lab_side=1):
        # vertical capacitor from (x,y) down to ground
        s.wire([(x,y),(x,y+14)],net)
        s.add(f'<line x1="{x-11}" y1="{y+14}" x2="{x+11}" y2="{y+14}" stroke="currentColor" stroke-width="2.2"/>')
        if polar:
            s.add(f'<path d="M{x-11} {y+24} Q{x} {y+18} {x+11} {y+24}" fill="none" stroke="currentColor" stroke-width="2.2"/>')
            s.text(x-15,y+12,'+',11,'end',700)
        else:
            s.add(f'<line x1="{x-11}" y1="{y+20}" x2="{x+11}" y2="{y+20}" stroke="currentColor" stroke-width="2.2"/>')
        s.wire([(x,y+(22 if polar else 20)),(x,y+34)],'gnd')
        s.gnd(x,y+34)
        s.text(x+15 if lab_side>0 else x-15,y+21,label,11,'start' if lab_side>0 else 'end',600)
    def gnd(s,x,y):
        s.add(f'<g stroke="currentColor" stroke-width="1.8"><line x1="{x-9}" y1="{y}" x2="{x+9}" y2="{y}"/><line x1="{x-5.5}" y1="{y+4}" x2="{x+5.5}" y2="{y+4}"/><line x1="{x-2}" y1="{y+8}" x2="{x+2}" y2="{y+8}"/></g>')
    def gndw(s,x,y,down=16):
        s.wire([(x,y),(x,y+down)],'gnd'); s.gnd(x,y+down)
    def pwr(s,x,y,net,up=16,label=None):
        c=C[net]; s.wire([(x,y),(x,y-up)],net)
        s.add(f'<line x1="{x-10}" y1="{y-up}" x2="{x+10}" y2="{y-up}" stroke="{c}" stroke-width="3"/>')
        s.text(x,y-up-6,label or NETNAME[net],12,'middle',700,c)
    def flag(s,x,y,net,label=None,anchor='start'):
        # net label to the right/left of a wire end
        c=C[net]; t=label or NETNAME[net]; w=8*len(t)+12
        x0=x if anchor=='start' else x-w
        s.add(f'<rect x="{x0}" y="{y-10}" width="{w}" height="20" rx="10" fill="{c}" fill-opacity="0.14" stroke="{c}" stroke-width="1.4"/>')
        s.text(x0+w/2,y+4,t,11.5,'middle',700,c)
    def switch(s,x1,y,x2,label):
        # horizontal pushbutton/switch between x1 and x2 (contacts)
        mx=(x1+x2)/2
        s.add(f'<circle cx="{mx-14}" cy="{y}" r="3" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="{mx+14}" cy="{y}" r="3" fill="none" stroke="currentColor" stroke-width="1.6"/>')
        s.add(f'<line x1="{mx-12}" y1="{y-4}" x2="{mx+15}" y2="{y-13}" stroke="currentColor" stroke-width="1.8"/>')
        s.text(mx,y-19,label,11,'middle',600)
    def vswitch(s,x,y1,y2,label,lab_side=1):
        my=(y1+y2)/2
        s.add(f'<circle cx="{x}" cy="{my-14}" r="3" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="{x}" cy="{my+14}" r="3" fill="none" stroke="currentColor" stroke-width="1.6"/>')
        s.add(f'<line x1="{x+4}" y1="{my-12}" x2="{x+13}" y2="{my+15}" stroke="currentColor" stroke-width="1.8"/>')
        s.text(x+(18 if lab_side>0 else -10),my+4,label,11,'start' if lab_side>0 else 'end',600)
    def note(s,x,y,lines,size=12):
        for i,l in enumerate(lines): s.text(x,y+i*(size+5),l,size,color='currentColor')
    def svg(s,aria):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" role="img" aria-label="{html.escape(aria)}" {FONT} style="max-width:100%;height:auto;color:#141210">'
                +''.join(s.o)+'</svg>')
