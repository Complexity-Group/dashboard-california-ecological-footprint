# SPDX-License-Identifier: GPL-3.0-only
"""Write California's harvest of each crop, 1961 to 2026, in tonnes.

    python scripts/extract_crops.py FOLDER

FOLDER holds the downloads listed in source-files/README.md:
    ca.tsv             USDA NASS Quick Stats, crops file, rows for California
    cas1993.txt, cas2002.txt, cas2008.txt
                       California annual statistical reviews, as text (pdftotext -layout)
    fruit.csv          USDA ERS, Fruit and Tree Nut Data
    fao.csv            FAOSTAT, crops and livestock products, rows for the United States (area 231)

Writes source-files/extracts/california_crop_production.csv. The basis column says
where each figure comes from:
    record   a California record for that year
    county   the county agricultural commissioners' reports for that year, set to the level of the
             state and farm census records
    share    the US harvest times California's share, set from years with both figures
    interp   between two recorded years
    held     held at the average of the nearest three recorded years
    none     not grown, or too little to be recorded
Also reads california_county_crop_reports.csv (from extract_counties.py),
california_farm_census_crops.csv and california_crops_1961-1983.csv (copied from printed tables), all in source-files/extracts.
Needs pandas and numpy.
"""
import csv
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

IN = Path(sys.argv[1])

def rows(fn,rx,col,after,n=10):
    L=open(IN / f'{fn}.txt', errors='replace').read().split('\n')
    i=next(k for k in range(after,len(L)) if re.search(rx,L[k])); out={}
    for l in L[i:i+30]:
        m=re.search(r'(?<![\d,.])((?:19|20)\d\d|\d\d-\d\d)\s+(\S.*)$',l)
        if not m: continue
        y=m.group(1); y=int(y) if len(y)==4 else (lambda a:a+(1900 if a>50 else 2000))(int(y[3:]))
        if out and y!=max(out)+1:
            if len(out)>=n: break
            continue
        t=m.group(2).split(); 
        out[y]=None
        if col<len(t):
            try: out[y]=float(t[col].replace(',',''))
            except ValueError: pass
        if len(out)==n: break
    return {k:v for k,v in out.items() if v is not None}
F93=dict(Apples='^Apples 3',Apricots='^Apricots ',Cherries='^Cherries, Sweet',Dates='^Dates ',Peaches='^Peaches, All',Pears='^Pears, All')
F02=dict(Apples='^ +Apples *$',Apricots='^ +Apricots *$',Cherries='^ +Cherries, Sweet',Dates='^ +Dates',Peaches='^ +Peaches, All',Pears='^ +Pears, All')
F08=dict(Apples='^ +Apples ',Apricots='^ +Apricots ',Cherries='^ +Cherries, Sweet',Dates='^ +Dates',Peaches='^ +Peaches, All',Pears='^ +Pears, All')
def merge(*d):
    o={}
    for x in d:
        for k,v in x.items(): o[k]=v
    return o
fruit={k:merge(rows('cas1993',F93[k],3,2615),rows('cas2002',F02[k],3,3040),rows('cas2008',F08[k],3,3210)) for k in F93}
V93={'Broccoli':(r'^ Total  +1984',5040),'Carrots':(r'^ Total  +1984',5080),'Cauliflower':(r'^ Total  +1984',5120),'Celery':('^CELERY',5130),'Sweet corn':('^CORN, SWEET',5140),'Lettuce head':('^LETTUCE ',5160),'Cantaloupe':('^MELONS ',5180),'Honeydew':('^ Honeydew',5190),'Onions':(r'^ ONIONS .*33,700',5245),'Tomatoes fresh':('^ TOMATOES ',5260),'Mushrooms':('^MUSHROOMS',5200)}
v93={k:rows('cas1993',a,2,b) for k,(a,b) in V93.items()}
v93['Tomatoes proc']=rows('cas1993','^ Tomatoes ',2,4970)
T=0.90718474; C=0.045359237; YR=range(1959,2027)
q=pd.read_csv(IN / 'ca.tsv',sep='\t',dtype=str,quoting=3)
q=q[(q.STATISTICCAT_DESC=='PRODUCTION')&(q.DOMAIN_DESC=='TOTAL')&(q.REFERENCE_PERIOD_DESC=='YEAR')&~q.UNIT_DESC.str.contains(r'\$')]
q=q.assign(Y=q.YEAR.astype(int),v=pd.to_numeric(q.VALUE.str.replace(',',''),errors='coerce')).dropna(subset=['v'])
q=q[q.Y>=1959]
e=pd.read_csv(IN / 'fruit.csv',dtype=str)
e=e[e.geographic_extent.eq('California')&e.variable.isin(['Production','Utilized production'])]
e=e.assign(Y=pd.to_numeric(e.year_value.str[:4]),v=pd.to_numeric(e.value,errors='coerce')).dropna(subset=['v'])
def Q(name):
    g=q[q.SHORT_DESC.str.startswith(name+' - PRODUCTION, MEASURED IN ') if ' MEASURED' not in name else q.SHORT_DESC.eq(name)]
    g=g.sort_values('LOAD_TIME') if 'LOAD_TIME' in g else g
    return g.groupby('Y').v.last().to_dict()
def E(c,seg='All',var=None,unit=None):
    g=e[e.commodity_element.eq(c)&e.market_segment.eq(seg)&e.variable.isin(['Production','Utilized production'])]
    if unit: g=g[g.unit.eq(unit)]
    return g.groupby('Y').v.last().to_dict()
def s(d,f): return {k:v*f for k,v in d.items()}
def add(*D):
    ks=set().union(*D); return {k:sum(d.get(k,0) for d in D) for k in ks}
us={}
with open(IN / 'fao.csv', encoding='latin-1') as f:
    for x in csv.DictReader(f):
        if x['Area Code']=='231' and x['Element']=='Production' and x['Value']: us.setdefault(x['Item'],{})[int(x['Year'])]=float(x['Value'])
def U(p): return next(v for k,v in us.items() if k.startswith(p))
def V(rx,a=4955,end=2002): return rows('cas2002',rx,2,a)
K=1000*C
P={}; SRC={}
# California's harvest in years before the other files begin, from printed yearbooks and a University of
# California report (safflower). Peaches and nectarines count only in
# years with both. Almonds are recorded shelled and prunes dried: put() below turns them into the usual weight.
OLD={}
with open('source-files/extracts/california_crops_1961-1983.csv') as fh:
    for x in csv.DictReader(fh): OLD.setdefault(x['crop'],{}).setdefault(x['item'],{})[int(x['year'])]=float(x['tonnes'])
def old(name,scale={}):
    D=OLD.get(name,{})
    ys=set.intersection(*(set(d) for d in D.values())) if D else set()
    return {y:sum(d[y]*scale.get(i,1) for i,d in D.items()) for y in ys}
SCALE={}
def put(name,main,fao=None,anch=None,ref=(1984,1985,1986)):
    """main: tonnes by year from California records; earlier years: US output (FAO) x California share."""
    od=old(name,SCALE.get(name,{})); anch=dict(anch or {})
    main={**od,**main}; d=dict(main); src={y:'record' for y in d}
    # a year with a record needs no estimate, and sets California's share for the years around it
    if fao is not None:
        anch={k:v for k,v in anch.items() if not any(y in od for y in ([k] if isinstance(k,int) else k))}
        anch.update({y:[v] for y,v in od.items()})
    if fao is not None:
        ref=[y for y in ref if y in main] or [y for y in sorted(main) if y>=1980][:3]
        sh={np.mean(ref):np.mean([main[y]/fao[y] for y in ref])}
        for y,t in (anch or {}).items():
            ys=[y] if isinstance(y,int) else list(y); sh[np.mean(ys)]=np.mean([t[i]/fao[z] for i,z in enumerate(ys)])
        xs=sorted(sh)
        for y in range(1961,int(max(ref))):
            if y not in d: d[y]=fao.get(y,0)*min(1,np.interp(y,xs,[sh[x] for x in xs])); src[y]='share'
    ys=sorted(k for k in d if 1961<=k)
    for y in range(1961,2027):
        if y not in d:
            if y>ys[-1]: d[y]=np.mean([d[z] for z in ys[-3:]]); src[y]='held'
            elif y<ys[0]: d[y]=0; src[y]='none'
            else: d[y]=np.interp(y,ys,[d[z] for z in ys]); src[y]='interp'
    P[name]=d; SRC[name]=src
bu=lambda lb:lb*0.45359237/1000
lb=0.45359237/1000
put('Barley',s(Q('BARLEY'),bu(48))); put('Maize',s(Q('CORN, GRAIN'),bu(56))); put('Oats',s(Q('OATS'),bu(32)))
put('Wheat',s(Q('WHEAT'),bu(60))); put('Rice, paddy',s(Q('RICE'),C))
put('Maize for forage and silage',s(Q('CORN, SILAGE'),T)); 
# alfalfa is recorded as dry hay; the world yield is for green weight. Crop maps built on the FAO data behind
# that yield give California 47.4 t per hectare around 2000, and its hay records for 1997 to 2003 give 15.6
with open('source-files/extracts/alfalfa_green_weight.csv') as fh:
    ga={x['item']:float(x['value']) for x in csv.DictReader(fh)}
GREEN=ga['green yield, California']/(ga['hay harvest, California']/ga['hay area, California']*T/0.40468564)
put('Alfalfa for forage and silage',s(Q('HAY, ALFALFA'),T*GREEN))
put('Seed cotton',add(s(add(Q('COTTON, UPLAND'),Q('COTTON, PIMA')),bu(480)),{k:v*T for k,v in Q('COTTON, COTTONSEED').items()}))
bn=Q('BEANS, DRY EDIBLE, INCL CHICKPEAS'); b2=Q('BEANS, DRY EDIBLE, (EXCL CHICKPEAS)'); ch=Q('CHICKPEAS')
put('Beans, dry',s({**{k:v+ch.get(k,0) for k,v in b2.items()},**bn},C))
put('Potatoes',s(Q('POTATOES'),C)); put('Sweet potatoes',s(Q('SWEET POTATOES'),C)); put('Sugar beet',s(Q('SUGARBEETS'),T))
put('Sorghum',s(Q('SORGHUM, GRAIN'),bu(56))); 
put('Linseed',{**s(Q('FLAXSEED'),bu(56)),1971:0}); P['Linseed'].update({y:0 for y in range(1971,2027)})
put('Hops',{**s(Q('HOPS'),lb),1985:0}); P['Hops'].update({y:0 for y in range(1985,2027)})
bx=lambda n,a,b: {k:v*(a if k<2011 else b)*lb for k,v in Q(n+', UTILIZED - PRODUCTION, MEASURED IN BOXES').items()}
put('Oranges',bx('ORANGES',75,80)); put('Lemons and limes',bx('LEMONS',76,80)); put('Grapefruit (inc. pomelos)',bx('GRAPEFRUIT',65,80)); put('Tangerines, mandarins, clem.',bx('TANGERINES',75,80))
# nuts: shelled almonds to in-shell with the ratio in NASS records
ai=Q('ALMONDS, IN SHELL'); ash=E('Almonds')  # M lb shelled
r=np.mean([ash[y]*1e6/ai[y] for y in ai if y in ash])
al={**ash,2026:Q('ALMONDS, SHELLED')[2026]/1e6}
SCALE['Almonds, with shell']={'shelled weight':1/r}
put('Almonds, with shell',{y:v*1e6*lb/r for y,v in al.items()},U('Almonds'),ref=(1980,1981,1982))
put('Walnuts, with shell',{**s(E('Walnuts'),T),**{2026:Q('WALNUTS, ENGLISH, UTILIZED, IN SHELL')[2026]*T}},U('Walnuts'),ref=(1980,1981,1982))
put('Pistachios',s(E('Pistachios'),1000*lb),U('Pistachios'),ref=(1980,1981,1982))
bul=48*lb
# prunes are recorded dried; the world yield of plums is for fresh weight. 0.35 is the accounts' own factor
FRESH=1/0.35
g=E('Grapes',unit='thousand tons'); gq=Q('GRAPES')
put('Grapes',{**s(g,1000*T),**s(gq,T)},U('Grapes'),{(1961,1962):[2804e3*T,2899e3*T],(1971,1972,1973):[3534e3*T,2266e3*T,3912e3*T]},ref=(1980,1981,1982))
pl=s(E('Plums'),T); pr=s(E('Prunes',unit='tons, dried basis'),T*FRESH)
SCALE['Plums and sloes']={'prunes, dried weight':FRESH}
put('Plums and sloes',add(pl,pr),U('Plums'),{(1961,1962):[(87e3+139e3*FRESH)*T,(84e3+148e3*FRESH)*T]},ref=(1980,1981,1982))
put('Peaches and nectarines',add(s({**fruit['Peaches'],**Q('PEACHES')},T),{y:v for y,v in s(E('Nectarines'),T).items() if y>=1984}),U('Peaches'),{(1961,1962):[40295e3*bul,43545e3*bul]})
put('Pears',s({**fruit['Pears'],**Q('PEARS')},T),U('Pears'),{(1961,1962):[14460e3*bul,15834e3*bul],(1971,1972,1973):[309e3*T,295.6e3*T,327.3e3*T]})
put('Apples',{**s(fruit['Apples'],T),**s(Q('APPLES'),lb)},U('Apples')); put('Apricots',s({**fruit['Apricots'],**Q('APRICOTS')},T),U('Apricots'))
put('Cherries',s({**fruit['Cherries'],**Q('CHERRIES, SWEET')},T),U('Cherries')); put('Dates',s({**fruit['Dates'],**Q('DATES')},T),U('Dates'))
put('Figs',s({**E('Figs'),**Q('FIGS')},T),U('Figs'),ref=(1980,1981,1982)); put('Avocados',s(E('Avocados'),T),U('Avocados'),ref=(1980,1981,1982))
put('Olives',s(E('Olives'),T),U('Olives'),ref=(1980,1981,1982)); put('Kiwi fruit',s(E('Kiwifruit'),T))
by=rows('cas1993','^Strawberries, All',2,3735); bs=by
so=E('Raspberries'); put('Raspberries',s(so,1000*lb),U('Raspberries'),ref=(1992,1993)); put('Blueberries',s(E('Blueberries'),1000*lb))
sq=Q('STRAWBERRIES')
def find(fn,rx,col,a): 
    try: return rows(fn,rx,col,a)
    except StopIteration: print('missing',fn,rx); return {}
s02=find('cas2002','^ +Strawberries, All',2,2500)
put('Strawberries',{**s(by,K),**{k:(v*K if v<1e5 else v*C) for k,v in s02.items()},**s(sq,C)},U('Strawberries'),{(1961,1962):[204.7e6*lb,207.9e6*lb],(1971,1972,1973):[3030*K,2847*K,3200*K]})
V02=lambda r:s(V(r),K)
fr=lambda n:{**s(Q(n+', FRESH MARKET'),C),**s(Q(n),C)}
br={**s(v93['Broccoli'],K),**V02('^ +Broccoli'),**fr('BROCCOLI')}
ca={**s(v93['Cauliflower'],K),**V02('^ +Cauliflower'),**fr('CAULIFLOWER')}
# 2003-2015 QuickStats all-use series where present
for n,d in (('BROCCOLI',br),('CAULIFLOWER',ca)): d.update(s(Q(n),C))
put('Cauliflowers and broccoli',add(br,ca),U('Cauliflowers')); 
hd={**s(v93['Lettuce head'],K),**V02('^ +Lettuce, Head'),**fr('LETTUCE, HEAD')}
lf={**V02('^ +Lettuce, Leaf'),**fr('LETTUCE, LEAF'),1992:6880*K}; ro={**V02('^ +Lettuce, Romaine'),**fr('LETTUCE, ROMAINE'),1992:4650*K}
lt=add(hd,lf,ro)
for y in range(1984,1992): lt[y]=hd[y]*np.interp(y,[1972,1992],[1,lt[1992]/hd[1992]])
put('Lettuce and chicory',lt,U('Lettuce'),{1961:[22500*K],1972:[32000*K]})
cr={**s(v93['Carrots'],K),**V02('^ +Carrots, All'),**{y:v+s(Q('CARROTS, PROCESSING'),T).get(y,0) for y,v in s(Q('CARROTS, FRESH MARKET'),C).items() if y>2002},**s(Q('CARROTS'),C)}
put('Carrots and turnips',cr,U('Carrots'))
on=add(s(Q('ONIONS, DRY, SPRING'),C),s(Q('ONIONS, DRY, SUMMER, STORAGE'),C),s(Q('ONIONS, DRY, SUMMER, NON-STORAGE'),C))
on={**s(v93['Onions'],K),**{y:v for y,v in V02('^ +Onions, All').items()},**{y:v for y,v in on.items() if y>2002},**s(Q('ONIONS, DRY'),C)}
put('Onions, dry',on,U('Onions'))
tf={**s(v93['Tomatoes fresh'],K),**V02('^ +Tomatoes, Fresh'),**s(Q('TOMATOES, IN THE OPEN, FRESH MARKET'),C)}
tp={**s(v93['Tomatoes proc'],T),**s(Q('TOMATOES, IN THE OPEN, PROCESSING'),T)}
tm={**add(tf,tp),**s(Q('TOMATOES, IN THE OPEN'),C)}
put('Tomatoes',tm,U('Tomatoes'),{(1961,1962):[2319e3*T+5552*K,3154e3*T+5492*K],(1971,1972,1973):[3879.7e3*T+6000*K,4526.15e3*T+6000*K,4861.4e3*T+6000*K]})
me=add({**s(v93['Cantaloupe'],K),**s(E('Cantaloupe'),K)},{**s(v93['Honeydew'],K),**V02('^ +Melons, Honeydew'),**fr('MELONS, HONEYDEW')})
put('Other melons (inc.cantaloupes)',me,U('Cantaloupes')); put('Watermelons',s(E('Watermelon'),K),U('Watermelons'),ref=(1990,1991,1992))
put('Maize, green',{**s(v93['Sweet corn'],K),**V02('^ +Corn, Fresh'),**fr('SWEET CORN')},U('Green corn'))
put('Mushrooms and truffles',{**s(v93['Mushrooms'],K),**V02('^ +Mushrooms'),**s(Q('MUSHROOMS, AGARICUS'),lb)},U('Mushrooms'))
put('Artichokes',{1992:1104*K,**V02('^ +Artichokes'),**s(Q('ARTICHOKES'),C)},U('Artichokes'),ref=(1992,1993)); 
put('Asparagus',{**s(rows('cas1993','^ ASPARAGUS',2,5005),K),**V02('^ +Asparagus'),**s(Q('ASPARAGUS'),C)},U('Asparagus'))
put('Beans, green',{**V02('^ +Beans, Fresh'),**fr('BEANS, SNAP')},U('String beans'),ref=(1993,1994))
put('Cabbages and other brassicas',{**V02('^ +Cabbage, Fresh'),**fr('CABBAGE')},U('Cabbages'),ref=(1993,1994))
put('Cucumbers and gherkins',{**V02('^ +Cucumbers, Fresh'),**fr('CUCUMBERS')},U('Cucumbers'),ref=(1993,1994))
put('Garlic',{1992:3795*K,**V02('^ +Garlic'),**s(Q('GARLIC'),C)},U('Green garlic'),ref=(1992,1993))
pb={1992:5700*K,**V02('^ +Peppers, Bell'),**s(Q('PEPPERS, BELL'),C)}; pc=s(Q('PEPPERS, CHILE'),C)
put('Chillies and peppers, green',{y:v+(pc.get(y,0)) for y,v in pb.items()},U('Chillies and peppers, green'),ref=(1992,1993))
put('Spinach',{**V02('^ +Spinach, Fresh'),**{y:v+s(Q('SPINACH, PROCESSING'),T).get(y,0) for y,v in s(Q('SPINACH, FRESH MARKET'),C).items()},**s(Q('SPINACH'),C)},U('Spinach'),ref=(1993,1994))
put('Pumpkins, squash and gourds',add(s(Q('PUMPKINS'),C),s(Q('SQUASH'),C)))
ce={**s(v93['Celery'],K),**V02('^ +Celery'),**s(Q('CELERY'),C)}
put('Vegetables fresh nes',ce,U('Other vegetables'))
sf=s(Q('SAFFLOWER'),lb); su=s(Q('SUNFLOWER'),lb); put('Sunflower seed',su,None)
# Crops the state statistics skip in some years: the county reports give the change from year to year,
# and the state or farm census records the level, through the ratio between the two in years with both.
CO={}; CE={}
with open('source-files/extracts/california_county_crop_reports.csv') as fh:
    for x in csv.DictReader(fh):
        if x['tonnes']: CO.setdefault(x['crop'],{})[int(x['year'])]=float(x['tonnes'])
with open('source-files/extracts/california_farm_census_crops.csv') as fh:
    for x in csv.DictReader(fh): CE.setdefault(x['crop'],{})[int(x['year'])]=float(x['tonnes'])
def county(name,years,rec,before=None,skip=None):
    """Fill years from the county reports; the ratio lies between those of the nearest years with both."""
    r={y:v/CO[name][y] for y,v in {**CE.get(name,{}),**rec}.items() if CO[name].get(y) and y!=skip}
    xs=sorted(r)
    return {y:CO[name][y]*(before if before and y<xs[0] else np.interp(y,xs,[r[x] for x in xs])) for y in years}
def fill(name,d):
    for y,v in d.items(): P[name][y]=v; SRC[name][y]='county'
# safflower: state records for 1984 to 1987 in the 1993 annual review, then from 2005
saf={**s(rows('cas1993','^ 1984 ',3,1318),1000*T),**sf}
# (the 1987 county reports leave out seed for planting, so that year does not set the level);
# no more than the whole US harvest
saf={**saf,**{y:min(v,U('Safflower')[y]) for y,v in county('Safflower seed',range(1988,2005),saf,1,1987).items()}}
put('Safflower seed',saf,U('Safflower'),ref=range(1980,1988))
for y in range(1988,2005): SRC['Safflower seed'][y]='county'
so=s(Q('SORGHUM, GRAIN'),bu(56)); fill('Sorghum',county('Sorghum',range(1990,2000),so))
fill('Sunflower seed',county('Sunflower seed',range(1980,2009),su))
pk={y:v for y,v in P['Pumpkins, squash and gourds'].items() if SRC['Pumpkins, squash and gourds'][y]=='record'}
m=np.mean([pk[y]/CO['Pumpkins, squash and gourds'][y] for y in range(2000,2010)])
fill('Pumpkins, squash and gourds',{y:CO['Pumpkins, squash and gourds'][y]*m for y in range(1980,2000)})
# before the county reports: held at 1980 to 1982, and for sunflower never above the change in the US harvest
for n in ('Pumpkins, squash and gourds','Sunflower seed'):
    for y in range(1961,1980): P[n][y]=np.mean([P[n][z] for z in (1980,1981,1982)])*(1 if n[0]=='P' else min(1,U('Sunflower')[y]/U('Sunflower')[1980])); SRC[n][y]='held'

with open('source-files/extracts/california_crop_production.csv','w',newline='') as fh:
    w=csv.writer(fh,lineterminator='\n'); w.writerow(['year','crop','tonnes','basis'])
    for n in sorted(P):
        for y in range(1961,2027): w.writerow([y,n,round(P[n][y]),SRC[n].get(y,'none')])
print(len(P),'crops written')
