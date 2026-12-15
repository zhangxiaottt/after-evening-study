from pathlib import Path
p=Path('campus.py')
s=p.read_text('utf8')
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
sub("for side in [-1,1]:\n collection('03", "exec((D/'room.py').read_text('utf8'))\nfor side in [-1,1]:\n collection('03")
sub('   box(x,7.24,z+1.78','   is41=level==0 and side<0 and k==2\n   if is41:room41()\n   else:box(x,7.24,z+1.78')
sub('   for d in [-.72,2.42]:window','   if not is41:\n    for d in [-.72,2.42]:window')
sub("collection('09","exec((D/'finish.py').read_text('utf8'))\ncollection('09")
sub("if kind in (0,2):rod((.17", """for j in [-1,1]:
   rod((j*.142,-.195,.89),(j*.134,-.206,1.178),.008,trim)
   rod((j*.057,-.177,1.235),(0,-.162,1.314),.011,pack)
   box(j*.08,-.296,1.008,.012,.012,.038,metal)
  for j in range(8):
   a0=pi*j/8;a1=pi*(j+1)/8
   rod((.134*cos(a0),-.255,1.052+.109*sin(a0)),(.134*cos(a1),-.255,1.052+.109*sin(a1)),.005,trim)
  if kind in (0,2):rod((.17""")
sub(" if pony:", """ for j in range(-4,5):
  a0=j*.21
  rod((.105*sin(a0),.057+.128*cos(a0),1.599),(.136*sin(a0)+.017,.056+.123*cos(a0),1.548+.018*cos(i+j*2)),.016,hair,.002)
 if i%4==2:
  for a0 in [-1,1]:
   box(a0*.045,.179,1.537,.077,.009,.007,trim)
   rod((a0*.083,.179,1.537),(a0*.111,.062,1.537),.004,trim)
   for j in range(12):
    b0=j*tau/12;b1=(j+1)*tau/12
    rod((a0*.046+.035*cos(b0),.179,1.518+.022*sin(b0)),(a0*.046+.035*cos(b1),.179,1.518+.022*sin(b1)),.003,trim)
 if pony:""")
sub('  rod((xx-.058,.087,.106),(xx+.058,.087,.106),.009,metal)',"""  for j in range(3):rod((xx-.046,.066+.02*j,.129-.01*j),(xx+.046,.074+.02*j,.129-.01*j),.004,'c1c4c5')
  loft([(.019,.076,.132,xx,.05),(.037,.078,.139,xx,.05)],'889192')""")
sub('S.view_settings.exposure=-1.12','S.view_settings.exposure=-1.93')
sub('(.024,.062,.167,1)','(.015,.036,.077,1)')
sub('w*(.8 if w>400 else .16)','w*(1.19 if w>1800 else .58 if w>400 else .22 if y>21 else .055 if z>3.4 else .126)')
sub('e*(.4 if e<2 else 1)',"e*(.44 if tex and e<2 else .18 if e<2 else 1.8 if tex=='signled' else .54 if key in ['fff0c8:6','ebfaff:7'] else 1)")
sub("R.random()<.34","R.random()<.18")
sub("1.37,.23,.091,cool if on or not level else metal","1.37,.23,.091,cool if on or (not level and k%2==0) else metal")
sub("cool if x==-2.08 or i==2 else metal","cool if x==-2.08 and i==1 else metal")
sub("if x==-2.08 or i==2:light","if x==-2.08 and i==1:light")
sub('2050 if','2560 if')
sub('cam(\'04','cam(\'04')
p.write_text(s,encoding='utf8')
p=Path('finish.py');s=p.read_text('utf8').replace('for s in [-1,1]:','for s in [1]:',1).replace('  if s<0:continue','  if k==0:').replace('  for x in [-4.16,4.16]:','   for x in [-4.16,4.16]:')
i=s.index('   for y in [-.15');j=s.index('  for x in [-8.32',i)
s=s[:i]+''.join(' '+line for line in s[i:j].splitlines(True))+s[j:]
p.write_text(s,encoding='utf8')

