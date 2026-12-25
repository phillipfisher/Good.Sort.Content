"""Generate the normative JSON Schema 2020-12 files. No runtime dependency."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S=ROOT/'schemas'
MODES=['color','shelf','shape','liquid','mixed']
DIFF=['beginner','easy','medium','hard','expert']
COLORS=['rose','amber','mint','sky','violet','orange','teal','navy','lime','plum']
SHAPES=['circle','square','triangle','diamond','star','heart','hexagon','crescent','cross','oval']
OBJECTS=['apple','pear','leaf','ball','book','cup','boat','kite','flower','shell']
ID={'type':'string','pattern':'^[a-z0-9]+(?:-[a-z0-9]+)*$','maxLength':100}
SHA={'type':'string','pattern':'^[0-9a-f]{64}$'}
def enum(values):return {'type':'string','enum':values}
def integer(a,b):return {'type':'integer','minimum':a,'maximum':b}
def string(n):return {'type':'string','minLength':1,'maxLength':n}
def arr(i,a,b,unique=False):return {'type':'array','items':i,'minItems':a,'maxItems':b,**({'uniqueItems':True} if unique else {})}
def obj(props,optional=()):return {'type':'object','properties':props,'required':[k for k in props if k not in optional],'additionalProperties':False}
def ref(name):return {'$ref':name+'.schema.json'}
def version():return {'const':1}
def nullable(t):return {'anyOf':[t,{'type':'null'}]}
def write(name,body):
    data={'$schema':'https://json-schema.org/draft/2020-12/schema','$id':'https://good-sort.invalid/schemas/'+name+'.schema.json',**body}
    (S/(name+'.schema.json')).write_text(json.dumps(data,indent=2)+'\n')
def main():
    S.mkdir(exist_ok=True)
    m=enum(MODES); d=enum(DIFF)
    kind=obj({'id':ID,'color':enum(COLORS),'shape':enum(SHAPES),'object':enum(OBJECTS)})
    target=obj({'attribute':enum(['color','shape']),'value':enum(COLORS+SHAPES)})
    container=obj({'id':ID,'role':enum(['stack','source','target','buffer']),'capacity':integer(1,80),'target':nullable(target),'items':arr(ID,0,80)})
    move=obj({'from':ID,'to':ID,'index':integer(0,79),'count':integer(1,6)})
    write('move',move)
    write('puzzle',obj({'schemaVersion':version(),'id':ID,'revision':integer(1,2147483647),'mode':m,'difficulty':d,'label':string(80),'origin':enum(['authored','generated']),'generatorVersion':version(),'seed':integer(1,4294967295),'themeId':ID,'themeRevision':integer(1,2147483647),'kinds':arr(kind,2,20),'containers':arr(container,2,16),'solution':arr(ref('move'),1,4096)}))
    entry=obj({'path':{'type':'string','pattern':'^puzzles/[a-z0-9-]+[.]json$'},'id':ID,'revision':integer(1,2147483647),'sha256':SHA,'bytes':integer(1,524288)})
    write('pack',obj({'schemaVersion':version(),'format':{'const':'goodsort'},'id':ID,'revision':integer(1,2147483647),'title':string(80),'puzzles':arr(entry,1,500)}))
    write('theme-manifest',obj({'schemaVersion':version(),'format':{'const':'goodsorttheme'},'id':ID,'revision':integer(1,2147483647),'theme':obj({'path':{'const':'theme.json'},'bytes':integer(1,65536),'sha256':SHA})}))
    hexcolor={'type':'string','pattern':'^#[0-9A-F]{6}$'}
    palette=obj({c:hexcolor for c in COLORS})
    appearance=obj({k:hexcolor for k in ['surface','panel','ink','muted','outline','accent','selection','success']})
    write('theme',obj({'schemaVersion':version(),'id':ID,'revision':integer(1,2147483647),'title':string(80),'light':appearance,'dark':appearance,'colors':palette,'colorSymbols':obj({c:enum(SHAPES) for c in COLORS}),'objectLabels':obj({c:string(32) for c in OBJECTS})}))
    file=obj({'format':enum(['goodsort','goodsorttheme']),'id':ID,'revision':integer(1,2147483647),'path':{'type':'string','pattern':'^[a-z0-9-]+[.](goodsort|goodsorttheme)$'},'bytes':integer(1,33554432),'sha256':SHA})
    write('catalog',obj({'schemaVersion':version(),'files':arr(file,1,50)}))
    frameId=enum(['first-sort','curious-sorter','tidy-trails'])
    write('frames',obj({'schemaVersion':version(),'frames':arr(obj({'id':frameId,'name':string(60),'file':{'type':'string','pattern':'^[a-z0-9-]+[.]png$'},'criterion':enum(['first-authored','three-modes','ten-authored']),'sha256':SHA,'bytes':integer(1,524288)}),3,3)}))
    write('sprites',obj({'schemaVersion':version(),'sprites':arr(obj({'id':enum(OBJECTS),'file':{'type':'string','pattern':'^[a-z0-9-]+[.]png$'},'sha256':SHA,'bytes':integer(1,524288)}),10,10)}))
if __name__=='__main__': main()
