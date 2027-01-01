#!/usr/bin/env python3
"""Compact mission control; nightly cached analytics."""
import html
import gen_analytics_sheet as data
from gen_ecsoc_quest import UI, INK, CREAM, PINK, YEL, LIME, box, text
BLUE,PUR="#8fb0ff","#c4a7ff"
def build():
    stats,langs,streak,leet=data.load()
    o=[]
    def label(x,y,s,n=14,w=700,a="middle",extra=""):
        return text(x,y,html.escape(str(s)),n,w,a,extra)
    def panel(x,y,w,h,c=CREAM,r=18):
        return box(x,y,w,h,c,r,False)
    o.append(panel(12,12,976,416,CREAM,25))
    o.append(panel(24,24,952,48,INK,14))
    o.append(label(44,55,"✦  CODE GALAXY / MISSION CONTROL",19,900,"start",'style="fill:#fffdf8"'))
    o.append('<circle cx="805" cy="48" r="6" fill="#b8f35b" class="blink"/>')
    o.append(label(820,53,"SYSTEM ONLINE",12,800,"start",'style="fill:#b8f35b"'))
    # orbital radar, fixed metrics
    o.append(panel(24,84,452,240,"#e9e5fa"))
    o.append(label(42,109,"01 / GITHUB TELEMETRY",13,900,"start"))
    o.append('<g transform="translate(146 218)"><circle r="83" fill="#d9d2f4" stroke="#a59ac8" stroke-width="1.5"/><circle r="72" fill="none" stroke="#8d82b4" stroke-dasharray="3 7"/><circle r="60" fill="#ffe14d" stroke="#17181c" stroke-width="2.8"/><g class="spin"><circle cy="-76" r="6" fill="#ff7eb6" stroke="#17181c" stroke-width="2"/><path d="M0 -83 A83 83 0 0 1 83 0" fill="none" stroke="#8d82b4" stroke-width="3" stroke-linecap="round"/></g></g>')
    o.append(label(146,218,streak["total"],29,900)+label(146,239,"contributions",11))
    for i,(key,name,c) in enumerate((("Commits (all time)","COMMITS",PINK),("Pull requests","PULL REQUESTS",BLUE),("Public repos","PUBLIC REPOS",LIME))):
        y=122+i*63
        o.append(panel(250,y,210,53,c,12))
        o.append(label(264,y+22,name,11,800,"start")+label(445,y+36,stats[key],25,900,"end"))
    # right console
    o.append(panel(488,84,488,240,"#f5f1eb"))
    o.append(label(506,109,"02 / CODING & LANGUAGE SIGNALS",13,900,"start"))
    o.append(label(510,137,"LEETCODE",11,900,"start"))
    o.append(label(510,173,leet["total"],32,900,"start")+label(510,190,"problems solved",11,700,"start"))
    parts=[(int(leet[k].split("/")[0].strip().replace(",","")),c,k) for k,c in (("easy",LIME),("medium",YEL),("hard",PINK))]
    total=max(1,sum(n for n,_,_ in parts))
    x=650
    for n,c,k in parts:
        w=306*n/total
        o.append(f'<rect x="{x}" y="130" width="{w}" height="12" fill="{c}" stroke="#17181c" stroke-width="1"/>')
        x+=w
    for i,(n,c,k) in enumerate(parts):
        x=650+i*102
        o.append(f'<circle cx="{x+5}" cy="161" r="4" fill="{c}" stroke="#17181c"/>')
        o.append(label(x+14,165,f"{k} {n}",11,700,"start"))
    o.append(label(650,188,f"Rating {leet['rating']}  /  Peak {leet['peak']}",11,700,"start"))
    o.append('<path d="M506 202H958" stroke="#b7b0a9" stroke-dasharray="4 5"/>')
    o.append(label(510,222,"LANGUAGE FUEL MIX",11,900,"start"))
    for i,((name,v),c) in enumerate(zip(langs,(YEL,BLUE,PINK,LIME,PUR))):
        x=510+i*90
        o.append(panel(x,234,78,68,"#fffdf8",9))
        o.append(label(x+39,250,name if name!="JavaScript" else "JS",10))
        o.append(f'<rect x="{x+9}" y="259" width="60" height="9" rx="4" fill="#e4e0db"/><rect x="{x+9}" y="259" width="{max(0,min(60,v*.6))}" height="9" rx="4" fill="{c}"/>')
        o.append(label(x+39,289,f"{v:.0f}%",15,900))
    # docking bay
    o.append(label(30,346,"03 / OPEN SOURCE DOCKING BAY",12,900,"start"))
    for i,(name,count,c) in enumerate((("MedTrack","94 commits",PINK),("MailGenie","24 commits",YEL),("Java / Spring","16+ repos",LIME))):
        x=24+i*320
        o.append(panel(x,356,312,60,c,13))
        o.append(f'<g transform="translate({x+32} 386)"><g class="float" style="animation-delay:-{i*.6}s"><path d="M-10 8L-17 15L-5 12M10 8L17 15L5 12" fill="#8fb0ff" stroke="#17181c" stroke-width="2"/><path d="M0 -19Q17 -3 7 12H-7Q-17 -3 0 -19Z" fill="#fffdf8" stroke="#17181c" stroke-width="2"/><circle cy="-4" r="4" fill="#8fb0ff" stroke="#17181c"/><path d="M-4 14L0 22L4 14" fill="#ff9f1c"/></g></g>')
        o.append(label(x+59,380,name,17,900,"start")+label(x+59,399,count,12,700,"start"))
        o.append(label(x+293,390,"↗",20,900,"end"))
    css="""text{font-family:'Fira Code',Consolas,'DejaVu Sans Mono',monospace;fill:#17181c}.spin{animation:spin 12s linear infinite}.blink{animation:blink 2s ease-in-out infinite}.float{animation:float 3s ease-in-out infinite}@keyframes spin{to{transform:rotate(360deg)}}@keyframes blink{50%{opacity:.45}}@keyframes float{50%{transform:translateY(-3px)}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}"""
    return '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440" role="img" aria-label="GitHub, LeetCode and open source analytics"><style>'+css+'</style>'+''.join(o)+'</svg>'
def main():
    (UI/"code-galaxy.svg").write_text(build(),encoding="utf-8")
if __name__=="__main__":
    main()
