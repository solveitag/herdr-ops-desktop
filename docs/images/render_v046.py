"""Documentation-only illustrations, constructed entirely from fictional text."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
BG, CARD, LINE, TEXT, MUTED = "#15181e", "#20252d", "#424b59", "#f3f5f8", "#a8b3c1"
BLUE, GREEN, PURPLE = "#82baf2", "#75d6ab", "#b3a3f6"
def screen():
    global im, draw
    im = Image.new("RGB", (1340, 840), BG)
    draw = ImageDraw.Draw(im)
def text(x, y, s, size=16, color=TEXT, bold=False, mono=False):
    font = ImageFont.truetype("DejaVuSansMono.ttf" if mono else "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", size)
    draw.text((x,y), s, font=font, fill=color)
def box(x,y,w,h,fill=CARD,stroke=LINE,r=7):
    draw.rounded_rectangle((x,y,x+w,y+h),r,fill,stroke)
def button(x,y,label,selected=False,w=None):
    w=w or int(draw.textlength(label,font=ImageFont.truetype("DejaVuSans.ttf",15)))+25
    box(x,y,w,34,"#334357" if selected else CARD,BLUE if selected else LINE)
    text(x+12,y+7,label,15)
    return x+w+7
def header(selected):
    box(16,12,1308,27,"#25384c",None,4)
    text(30,17,"FICTIONAL DEMO  /  DOCUMENTATION ILLUSTRATION",14,BLUE,True)
    box(18,56,35,35,"#25384c",None,6)
    for i,c in enumerate((BLUE,PURPLE,GREEN,BLUE,GREEN,PURPLE)):
        box(24+(i%3)*9,64+(i//3)*10,7,7,c,None,2)
    text(65,56,"Engineering Ops",25,bold=True); text(313,65,"v0.4.6",15,MUTED)
    x=18
    for label in ("Board","PRs (2)","Activity","Digest","Workspaces","Projects","Reports","Health","Attention (1)"):
        x=button(x,108,label,label==selected)
    button(1040,108,"Services");button(1140,108,"Settings");button(1240,108,"Help")
def agent(x,y,name,role,state):
    box(x,y,309,71)
    text(x+12,y+10,name,16,bold=True);text(x+12,y+35,role,14,MUTED)
    text(x+220,y+38,state,13,GREEN if state=="Done" else BLUE)
def save(name):
    im.quantize(colors=128).save(HERE/name,optimize=True)
screen();header("Board")
x=18
for label,sel in (("Search ticket or agent",False),("Labels: 2 selected",True),("Saved views & alerts",False),("All projects",True),("Show backlog",False)):
    x=button(x,154,label,sel)
text(1035,164,"Linear: Current   GitHub: Current",15,GREEN)
lanes=[
    ("Queue",PURPLE,[("ENG-104","Prepare sample release notes","Documentation","Feature"),("ENG-108","Review demo navigation","Project Horizon","Improvement")]),
    ("In Progress",BLUE,[("ENG-102","Add example import validation","Project Atlas","Feature"),("ENG-106","Improve fictional report filters","Project Horizon","Improvement")]),
    ("Done · 7d",GREEN,[("ENG-101","Complete sample project setup","Project Atlas","Feature"),("ENG-103","Verify demo fixture","Project Horizon","Improvement")])]
for i,(name,color,rows) in enumerate(lanes):
    x=18+i*438;box(x,205,426,300,"#1b2027")
    box(x+8,213,410,36,"#2b3544",None);text(x+20,221,name,18,color,True)
    for j,(ticket,title,project,label) in enumerate(rows):
        y=258+j*116;box(x+8,y,410,108);text(x+20,y+9,ticket,14,MUTED)
        text(x+20,y+31,title,16,TEXT,True)
        text(x+20,y+56,project,14,MUTED);box(x+20,y+78,111,24,"#344154",None)
        text(x+27,y+81,label,13)
box(18,518,980,304,"#10141a");text(32,531,"Coordinator    Product Engineer    Reviewer",17,MUTED)
for i,s in enumerate(("Example session (fictional)","","> Validate the example import fixture","  Checking sample records","  All 12 fictional tests passed.","","  Ready for review.")):
    text(38,580+i*27,s,17,"#d2dce8",mono=True)
box(1009,518,315,304);text(1023,531,"Spaces (2)   Agents (3)",17,bold=True)
button(1024,562,"Space: All",True);button(1147,562,"Grouped",True)
text(1024,605,"Project Atlas (2)",15,MUTED,True)
agent(1012,630,"Coordinator","ENG-102 · Codex","Working")
agent(1012,707,"Product Engineer","ENG-104 · Codex","Done")
save("demo-workspace-v046.png")
screen();header("Workspaces")
button(18,154,"Saved views & alerts")
text(1035,164,"Linear: Current   GitHub: Current",15,GREEN)
for i,(name,stats,rows) in enumerate([
    ("Project Atlas","2 agents   •   1 working   •   0 need you   •   2 linked tickets",(("Coordinator","Working"),("Product Engineer","Done"))),
    ("Project Horizon","1 agent   •   0 working   •   1 need you   •   1 linked ticket",(("Reviewer","Needs you"),))]):
    y=211+i*277;box(18,y,1306,257)
    text(38,y+17,name,23,bold=True);text(38,y+59,stats,18,BLUE)
    for j,(n,state) in enumerate(rows):
        text(38,y+112+j*53,n,19);text(315,y+112+j*53,state,17,GREEN if state=="Done" else BLUE)
save("demo-workspaces-v046.png")
