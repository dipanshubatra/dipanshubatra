#!/usr/bin/env python3
import html
import gen_analytics_sheet as data
from gen_ecsoc_quest import UI,INK,CREAM,PINK,YEL,LIME,box,text
BLUE,PUR="#8fb0ff","#c4a7ff"
def build():
    stats,langs,streak,leet=data.load()
    o=[]
    def b(x,y,w,h,c,r=12): return box(x,y,w,h,c,r,False)
    def t(x,y,s,n=14,w=800,a="middle",extra=""): return text(x,y,html.escape(str(s)),n,w,a,extra)
    o.append(b(45,15,910,514,PINK,30)+b(55,25,890,494,CREAM,24))
    o.append(b(70,38,860,48,YEL,13)+t(500,69,"★  THE DEV VENDING MACHINE  ★",23))
    o.append(b(70,98,620,245,INK,18))
    o.append(b(82,110,596,221,"#e7e4fa",12))
    items=[(streak["total"],"Contributions",YEL),(stats["Commits (all time)"],"Commits",PINK),(stats["Pull requests"],"Pull requests",BLUE),(stats["Public repos"],"Public repos",LIME),(leet["total"],"LeetCode solved",PUR),(leet["rating"],"LeetCode rating","#ffb266")]
    for i,(v,name,c) in enumerate(items):
        x=94+(i%3)*194;y=118+(i//3)*105
        o.append(b(x,y,180,94,"#fffdf8",10))
        o.append(f'<g class="product" style="animation-delay:-{i*.45}s">'+b(x+12,y+8,156,70,c,12)+t(x+90,y+39,v,27)+t(x+90,y+59,name,12)+f'<path d="M{x+24} {y+16}h25" stroke="white" stroke-width="4" stroke-linecap="round"/></g>')
        o.append(f'<path d="M{x+5} {y+86}h170" stroke="#17181c" stroke-width="5" stroke-linecap="round"/>')
    o.append(b(704,98,226,245,"#d9e8ff",16)+t(817,122,"SELECT YOUR STACK",13))
    for i,((name,v),c) in enumerate(zip(langs,(YEL,BLUE,PINK,LIME,PUR))):
        y=135+i*27
        o.append(t(716,y+13,name if name!="JavaScript" else "JS",11,800,"start"))
        o.append(f'<rect x="800" y="{y+2}" width="78" height="12" rx="6" fill="#fffdf8"/><rect x="800" y="{y+2}" width="{max(0,min(78,v*.78))}" height="12" rx="6" fill="{c}" stroke="#17181c" stroke-width="1"/>')
        o.append(t(917,y+13,f"{v:.0f}%",11,900,"end"))
    o.append(t(817,284,"E "+leet["easy"].split("/")[0]+" · M "+leet["medium"].split("/")[0]+" · H "+leet["hard"].split("/")[0],10))
    o.append(t(817,299,"Peak "+str(leet["peak"]),10))
    o.append(b(718,307,198,24,LIME,12)+t(817,323,"●  READY TO DISPENSE",10))
    o.append(b(70,445,860,62,INK,13))
    o.append(b(70,352,620,82,"#d9d2f4",14))
    o.append(b(83,364,594,58,INK,10))
    o.append('<path d="M96 409H664" stroke="#8fb0ff" stroke-width="3" stroke-dasharray="7 8" class="belt"/>')
    o.append('<g transform="translate(150 386)"><g class="coil">'+''.join(f'<ellipse cx="{j*12}" cy="0" rx="8" ry="17" fill="none" stroke="#c4a7ff" stroke-width="3"/>' for j in range(10))+'</g></g>')
    o.append('<g transform="translate(270 383)"><g class="packet">'+b(-22,-15,44,30,YEL,7)+t(0,5,"{ }",14)+'</g></g>')
    o.append('<g transform="translate(565 372)"><g class="flap">'+b(0,0,94,38,"#8fb0ff",7)+t(47,23,"PUSH",12)+'</g></g>')
    o.append(b(704,352,226,82,"#d9e8ff",14))
    o.append('<g class="press">'+b(719,365,88,54,YEL,12)+t(763,386,"SELECT",11)+t(763,403,"A1",15)+'</g>')
    o.append(b(817,365,98,54,INK,10)+t(866,386,"DISPENSE",10,800,extra='style="fill:#b8f35b"')+t(866,403,"●",15,800,extra='style="fill:#b8f35b" class="signal"'))
    o.append('<path d="M95 114L160 114 95 179Z" fill="white" opacity=".24"/><path d="M605 114H663L663 172Z" fill="white" opacity=".20"/>')
    for i,(name,count,c) in enumerate((("MedTrack","94 commits",PINK),("MailGenie","24 commits",YEL),("Java / Spring","16+ repos",LIME))):
        x=83+i*280
        o.append(b(x,455,270,42,c,9)+t(x+135,473,name,14)+t(x+135,489,count,10))
    o.append(b(100,529,95,10,INK,4)+b(805,529,95,10,INK,4))
    o.append('<g transform="translate(950 315)"><g class="coin"><circle r="15" fill="#ffe14d" stroke="#17181c" stroke-width="2"/><path d="M-5 0H5M0 -6V6" stroke="#17181c" stroke-width="2"/></g></g>')
    css="text{font-family:'Fira Code',Consolas,monospace;fill:#17181c}.product{animation:float 8s ease-in-out infinite}.coil{animation:coil 8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}.packet{animation:packet 8s infinite}.flap{animation:flap 8s ease-in-out infinite;transform-origin:0 0}.press{animation:press 8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}.signal{animation:signal 8s infinite}.belt{animation:belt 1s linear infinite}@keyframes belt{to{stroke-dashoffset:-30}}@keyframes coil{0%,20%,65%,100%{transform:scaleY(1)}30%,45%{transform:scaleY(.45)}37%,53%{transform:scaleY(1)}}@keyframes packet{0%,25%{opacity:0;transform:translateX(-20px)}28%{opacity:1}55%{transform:translateX(230px)}65%,78%{opacity:1;transform:translate(320px,12px) rotate(8deg)}85%,100%{opacity:0;transform:translate(320px,12px)}}@keyframes flap{0%,52%,90%,100%{transform:scaleY(1)}62%,78%{transform:scaleY(.25)}}@keyframes press{0%,12%,25%,100%{transform:scale(1)}18%{transform:scale(.91)}}@keyframes signal{0%,20%,80%,100%{opacity:.4}30%,70%{opacity:1}}.coin{animation:coin 4s ease-in-out infinite}@keyframes float{50%{transform:translateY(-3px)}}@keyframes coin{0%,100%{transform:translateY(-12px) rotate(-15deg)}50%{transform:translateY(8px) rotate(15deg)}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
    return '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="550" viewBox="0 0 1000 550" role="img" aria-label="Developer vending machine: GitHub and coding statistics"><style>'+css+'</style>'+''.join(o)+'</svg>'
def main():
    (UI/"dev-vending-machine-v2.svg").write_text(build(),encoding="utf-8")
if __name__=="__main__":main()
