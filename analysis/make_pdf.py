from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.enums import TA_LEFT
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'writeup'/'Home_Advantage_Writeup.pdf'
W,H=A4; M=42; BW=W-2*M
c=canvas.Canvas(str(OUT),pagesize=A4);c.setTitle('Does the crowd change the game?');c.setSubject('Probability for AI final project: Bundesliga 2019/20')
green='#103B35'; ink='#19312C'; muted='#435751'; pale='#E9F2EC'; accent='#18794E'; gray='#60777D'
def color(s):return HexColor(s)
def rect(x,y,w,h,col,r=0):
 c.setFillColor(color(col)); (c.roundRect(x,y,w,h,r,fill=1,stroke=0) if r else c.rect(x,y,w,h,fill=1,stroke=0))
def txt(x,y,s,size=11,font='Helvetica',col=ink):
 c.setFont(font,size);c.setFillColor(color(col));c.drawString(x,y,s)
def para(s,y,size=11.3,leading=15.4,col=ink,width=BW,x=M):
 st=ParagraphStyle('p',fontName='Helvetica',fontSize=size,leading=leading,textColor=color(col),spaceAfter=0); p=Paragraph(s,st); w,h=p.wrap(width,1000);p.drawOn(c,x,y-h);return y-h
def heading(s,y):
 txt(M,y,s,15,'Helvetica-Bold',green);return y-9

def footer(n):
 c.setStrokeColor(color('#CCD9D1'));c.line(M,38,W-M,38);txt(M,21,'PROBABILITY FOR AI  |  FALL 2026',11,'Helvetica-Bold',muted);c.setFont('Helvetica',11);c.setFillColor(color(muted));c.drawRightString(W-M,21,f'{n} / 2')

rect(0,H-157,W,157,green);txt(M,H-35,'STANFORD CODE IN PLACE  /  FINAL PROJECT',11,'Helvetica-Bold','#D3E9D9');txt(M,H-72,'Does the crowd change the game?',25,'Helvetica-Bold','#FFFFFF');para('Do football teams win more often at home when fans are in the stadium?',H-87,14,17,'#FFFFFF');txt(M,H-140,'Probability for AI, Fall 2026  |  Bundesliga 2019/20',11,'Helvetica','#D3E9D9')
y=H-182
y=heading('The question',y);y=para('I want to know whether a football team is more likely to win at home when spectators are present. Fans, coaches and analysts care because crowd support may be part of home advantage. The working hypothesis is that the home-win probability is higher with fans; this is an AI-proposed hypothesis, not a recorded personal prior.',y)-20
y=heading('The data',y);y=para('I used all 306 completed matches from the 2019/20 German Bundesliga (18 clubs) in openfootball [1]. Full-time scores were transcribed in matchday order. The 223 games before 11 March 2020 are classified as with fans; the 83 games on or after that date are classified as without fans, using DFL policy [2]. This includes two postponed fixtures in matchdays 21 and 24. No league matches were excluded; cups and playoffs are outside the scope. Attendance is inferred, not measured individually.',y)-20
y=heading('The model',y);y=para('Each match is a Bernoulli trial: a home win is 1, while a draw or away win is 0. The story has two parameters: p<sub>F</sub>, the probability of a home win with fans, and p<sub>E</sub>, the probability without fans. Within each group, the model assumes independent matches with a constant probability. I fit each parameter by maximizing the score (log<sub>10</sub> likelihood):',y)-12
rect(M,y-62,BW,62,pale,7);txt(M+13,y-22,'Score = w log10(p) + (n - w) log10(1 - p)',12,'Helvetica-Bold',green);txt(M+13,y-43,'Best parameter = w / n, where w is wins and n is matches.',11,'Helvetica',ink);y-=79
y=para('The training set gives p<sub>F</sub> = 69/153 = <b>45.1%</b> and p<sub>E</sub> = 18/54 = <b>33.3%</b>. A simpler baseline uses one probability for every match: 87/207 = 42.0%. The model does not try to predict individual team strength.',y)-20
y=heading('The test',y);y=para('The split rule reserves every third matchday (3, 6, ..., 33) as the locked test set: 99 matches (70 with fans, 29 without). The other 207 matches determine all parameters. The held-out rows are evaluated only after fitting; the published scores were visible during AI transcription, so the holdout is computational rather than a fully blind experiment.',y)
assert y>125,y;txt(M,105,'Student name:',11,'Helvetica-Bold',green);c.acroForm.textfield(name='student_name',tooltip='Enter your name before submission',x=M+87,y=97,width=260,height=21,fontName='Helvetica',fontSize=11,borderStyle='underlined',borderColor=color('#60777D'),fillColor=white,textColor=color(ink),forceBorder=True);footer(1);c.showPage()
# Page 2
rect(0,H-91,W,91,green);txt(M,H-34,'RESULTS  /  HELD-OUT EVIDENCE',11,'Helvetica-Bold','#D3E9D9');txt(M,H-66,'A crowd advantage, with uncertainty',23,'Helvetica-Bold','#FFFFFF')
y=H-114
y=heading('Results',y);y=para('Across the whole season, the home-win rate was <b>43.0%</b> (96/223) with fans and <b>32.5%</b> (27/83) without fans: a 10.5 percentage-point difference.',y)-14
# bar figure scale 0-100, with all season labels
x0=M+114; width=BW-160
for i,(label,num,den,col) in enumerate([('Fans present',96,223,accent),('No fans',27,83,gray)]):
 yy=y-i*33;txt(M,yy-14,label,11,'Helvetica-Bold');rect(x0,yy-18,width,21,'#E3EAE5',4);rect(x0,yy-18,width*num/den,21,col,4);txt(x0+width*num/den+8,yy-13,f'{100*num/den:.1f}%',11,'Helvetica-Bold')
y-=69;y=para('<b>Figure 1.</b> Full-season home-win rates (each track represents 100% of its group).',y,11,14,muted)-17
# table manually
headers=['Attendance','Predicted','Test observed','Wins / games']; xs=[M+9,M+171,M+278,M+404]
rect(M,y-25,BW,25,green,4)
for x,s in zip(xs,headers):txt(x,y-16,s,11,'Helvetica-Bold','#FFFFFF')
for i,row in enumerate([['Fans present','45.1%','38.6%','27/70'],['No fans','33.3%','31.0%','9/29']]):
 yy=y-25-i*25;rect(M,yy-25,BW,25,'#EDF4EE' if i==0 else '#F5F7F5');
 for x,s in zip(xs,row):txt(x,yy-16,s,11,'Helvetica')
y-=82;y=para('<b>Figure 2.</b> Fixed training probabilities compared with the locked test set. The test gap is 7.5 percentage points (from unrounded rates).',y,11,14,muted)-12
y=para('The two-parameter test score is <b>-28.35</b>, versus <b>-28.47</b> for the baseline (higher is better). The weighted average calibration gap is 5.3 percentage points versus 5.7 for the baseline. This is the average absolute prediction-to-observation gap, weighted by group size. The fitted model is somewhat overconfident in both groups.',y)-18
y=heading('How sure are you?',y);y=para('The direction is consistent across training and test, but the fitted gap of 11.8 percentage points has a rough 95% Normal interval from -3.1 to 26.6 percentage points (assuming independence). Zero is plausible. Crowd presence is linked to the COVID-19 break; fixture difficulty, team strength, fitness and repeated teams may affect the result. I would change my conclusion if more seasons or a team-strength-adjusted model found no gap. This is evidence of association, not proof of causation.',y)-16
y=heading('Sources and AI disclosure',y);y=para('[1] <link href="https://openfootball.github.io/deutschland/2019-20_1-bundesliga.html" color="#0B6045"><u>openfootball: Deutsche Bundesliga 2019/20</u></link> (CC0/public domain).<br/>[2] <link href="https://media.bundesliga-gruppe.de/sites/3/2021/03/EN_DFL_Wirtschaftsreport_2021_M.pdf" color="#0B6045"><u>DFL, The 2021 Economic Report</u></link>, printed p. 9 (spectator policy).<br/>ChatGPT assisted with design choices, transcription, calculations, code and writing. The student selected the question and source; review and personal interpretation are pending. See AI-NOTES.md.',y,11,14)
assert y>48,y;footer(2);c.save();print(OUT)
