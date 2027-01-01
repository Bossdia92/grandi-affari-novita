# controlla novita.json prima di metterlo online: python3 controlla.py
import json,re,sys,datetime
E=[]
def no(c,t):
    if not c:E.append(t)
s=open('novita.json',encoding='utf-8').read();j=json.loads(s)
MO='percorso gara raccolta semina consegne foto discesa'.split();AM='prato citta bosco campagna medit neve deserto savana giungla spiaggia mare steppa'.split()
MZ='piedi quad jeep cavallo dromedario slitta barca kayak bici sci gommone'.split()
FO='stella dono lanterna zucca uovo gemma fiore libro pacco moneta palla fungo conchiglia coppa anfora palloncino tamburo nota bobina cesto bottiglia alberello capsula'.split()
AD='bandierine gazebo palco abetenatale pupazzo arco lampioni castello falo tavoli segnale casetta telescopio'.split()
def pezzi(L,t):
    no(isinstance(L,list) and 0<len(L)<=28,t+': da 1 a 28 pezzi')
    for p in L:
        m={'b':3,'s':1,'c':3,'k':2,'t':2}.get(p[0]);no(m,t+': pezzo sconosciuto '+str(p[0]))
        if m:
            no(all(isinstance(x,(int,float)) and .01<=x<=8 for x in p[1:m+1]),t+': misure tra 0.01 e 8 '+str(p));no(re.fullmatch(r'#[0-9a-fA-F]{6}',str(p[m+1])),t+': colore '+str(p));no(len(p)>=m+5 and all(isinstance(x,(int,float)) for x in p[m+2:]),t+': posizione '+str(p))
def dat(x):return x is None or re.fullmatch(r'(\d{4}-)?\d\d-\d\d',x)
no(j.get('formato')==1,'formato deve essere 1');no(re.fullmatch(r'\d{4}-\d\d-\d\d',j.get('data','')),'data');no(j['data']<=(datetime.date.today()+datetime.timedelta(1)).isoformat(),'data nel futuro');no(len(s)<300000,'file troppo grande')
no(len(j['attivita'])<=60,'massimo 60 attivita');no(len(j['negozi'])<=24,'massimo 24 negozi');ids=set()
for a in j['attivita']:
    t='attivita '+str(a.get('id'));no(re.fullmatch(r'[a-z0-9-]{2,40}',a.get('id','')),t+': id');no(a['id'] not in ids,t+': doppione');ids.add(a['id'])
    no(0<len(a.get('nome',''))<=44,t+': nome fino a 44');no(0<len(a.get('testo',''))<=90,t+': testo fino a 90');no(len(a.get('storia',''))<=420,t+': storia fino a 420');no(len(a.get('fine',''))<=140,t+': fine fino a 140');no(a.get('emoji'),t+': emoji')
    no(a.get('modo') in MO,t+': modo');no(a.get('ambiente') in AM or a.get('modo')=='discesa',t+': ambiente');m=a.get('mezzo','piedi')
    if isinstance(m,dict):pezzi(m['forma'],t+' mezzo');no(3<=m.get('velocita',0)<=22,t+': velocita 3-22');no('sella' in m and len(m['sella'])==4 and m['sella'][3] in 'scpkb',t+': manca la sella')
    else:no(m in MZ,t+': mezzo')
    acqua=m in('barca','kayak') or isinstance(m,dict) and m.get('acqua');no(bool(acqua)==(a.get('ambiente')=='mare'),t+': barche solo in mare e viceversa')
    if a.get('ambiente')=='mare':no(a['modo'] in('gara','percorso','raccolta'),t+': in mare solo gara, percorso, raccolta')
    if a['modo']=='discesa':no(m in('sci','bici','gommone'),t+': discesa con sci, bici o gommone')
    no(3<=a.get('quanti',8)<=14,t+': quanti 3-14');no(0<=a.get('prezzo',20)<=300,t+': prezzo');no(dat(a.get('dal')) and dat(a.get('al')),t+': date')
    if a['modo'] in('raccolta','semina','consegne'):
        c=a.get('cosa',{});no(c.get('nome') and c.get('plurale') and c.get('emoji'),t+': cosa');no(c.get('forma') in FO or 'pezzi' in c,t+': forma')
        if 'pezzi' in c:pezzi(c['pezzi'],t+' cosa')
    for x in a.get('addobbi',[]):
        if isinstance(x,str):no(x in AD,t+': addobbo '+x)
        else:pezzi(x,t+' addobbo')
ids=set()
for n in j['negozi']:
    t='negozio '+str(n.get('id'));no(re.fullmatch(r'[a-z0-9]{2,30}',n.get('id','')),t+': id');no(n['id'] not in ids,t+': doppione');ids.add(n['id']);no(0<len(n.get('nome',''))<=28,t+': nome fino a 28');no(re.fullmatch(r'#[0-9a-f]{6}',n.get('colore','')),t+': colore')
    no(1<=n['livello']<=20,t+': livello');no(n['costo']*1.2<=n['prezzo']<=n['costo']*6,t+': prezzo tra 1.2 e 6 volte il costo');no(.5<=n['richiesta']<=14,t+': richiesta');no(n['banco'] in 'vase giftstand crates fryer bookcase winerack'.split(),t+': banco');no(len(n['prodotti'])==3 and all(p.get('nome') and p.get('emoji') and len(p['nome'])<=22 for p in n['prodotti']),t+': tre prodotti')
C=j.get('cinema',[]);no(isinstance(C,list) and len(C)<=120,'cinema: massimo 120');V=set()
for x in C:
    no(isinstance(x,list) and 3<=len(x)<=4 and 0<len(x[0])<=70 and re.fullmatch(r'\d{4}-\d\d-\d\d',x[1]) and (len(x)<4 or re.fullmatch(r'\d{4}-\d\d-\d\d',x[3])),'cinema: '+str(x));no(x[0].lower() not in V,'cinema doppione '+str(x[0]));V.add(x[0].lower())
print('\n'.join('ERRORE '+e for e in E) or 'TUTTO OK: %d attivita, %d negozi, data %s'%(len(j['attivita']),len(j['negozi']),j['data']));sys.exit(bool(E))
