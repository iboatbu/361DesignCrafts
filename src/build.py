import re,sys,itertools
base='/mnt/project-files/brand/logo-set/361DesignCrafts_LogoSet/'
def svg(p):
    s=open(base+p,encoding='utf-8').read()
    s=re.sub(r'<\?xml[^>]*\?>','',s)
    s=re.sub(r"\s(width|height)='[^']*'",'',s,count=2)
    # ring: wrap the run of <line> elements
    first=s.find('<line'); last=s.rfind('<line'); end=s.find('/>',last)+2
    s=s[:first]+"<g class='ring'>"+s[first:end]+"</g>"+s[end:]
    # confetti: the rects between ring and the symbol group
    a=s.find("</g>",s.find("<g class='ring'>"))+4; b=s.find("<g transform='rotate(-7",a)
    s=s[:a]+s[a:b].replace("<rect ","<rect class='confetti' ")+s[b:]
    # 361 underline on the parent mark
    s=s.replace("<rect x='75' y='129'","<rect class='underline' x='75' y='129'")
    # pencil: inner group that can move without losing placement
    m=re.search(r"<g transform='translate\([^']*\) rotate\(40\) scale\(0\.85\)'>",s)
    close=s.find('</g>',m.end())
    s=s[:m.end()]+"<g class='pencil'>"+s[m.end():close]+"</g>"+s[close:]
    return s.strip()
m={'PARENT_H':svg('parent/svg/parent_horizontal_full.svg'),
   'CAL_ICON':svg('calencraft/svg/calencraft_icon_full.svg'),
   'PLAN_ICON':svg('planner/svg/planner_icon_full.svg'),
   'INV_ICON':svg('invitation/svg/invitation_icon_full.svg'),
   'BDAY_ICON':svg('birthday/svg/birthday_icon_full.svg')}
t=open(sys.argv[1],encoding='utf-8').read()
n=itertools.count()
for k,v in m.items():
    while '{{%s}}'%k in t:
        i=next(n); vv=v.replace("id='cu'","id='cu%d'"%i).replace("url(#cu)","url(#cu%d)"%i)
        t=t.replace('{{%s}}'%k,vv,1)
open(sys.argv[2],'w',encoding='utf-8').write(t)
print(len(t))
