"""Publica um Reel no Instagram pela API oficial da Meta. So usa a biblioteca padrao do Python.
Uso: python publicar.py lei-01 testar|publicar      (a chave vem da variavel IG_TOKEN)"""
import json,os,sys,time,urllib.error,urllib.parse,urllib.request
TOKEN=os.environ.get('IG_TOKEN','').strip()
ANTIGA=TOKEN.startswith('IG')   # chave do Instagram Login; as novas (Unified Login) comecam com EAA
API=os.environ.get('IG_API') or ('https://graph.instagram.com/v26.0' if ANTIGA else 'https://graph.facebook.com/v26.0')
CONTA=os.environ.get('IG_CONTA','omestrecorvo_')
ESPERA=float(os.environ.get('IG_ESPERA','20'))

def parar(msg):
    aviso('❌ '+msg);sys.exit(1)
def aviso(msg):
    print(msg,flush=True)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a',encoding='utf-8') as f:f.write(msg+'\n\n')
def chamar(caminho,dados=None,**q):
    url=f'{API}/{caminho}'+('?'+urllib.parse.urlencode(q) if q else '')
    r=urllib.request.Request(url,data=urllib.parse.urlencode(dados).encode() if dados else None,headers={'Authorization':'Bearer '+TOKEN})
    try:
        with urllib.request.urlopen(r,timeout=60) as x:return json.load(x)
    except urllib.error.HTTPError as e:
        try:er=json.load(e).get('error',{})
        except Exception:er={}
        if er.get('code')==190:parar('A chave do Instagram venceu ou esta errada. Gere outra e troque o segredo IG_TOKEN.')
        parar(f"O Instagram recusou ({er.get('code',e.code)}): {er.get('error_user_msg') or er.get('message') or 'sem detalhes'}")
    except OSError as e:parar(f'Sem resposta do Instagram: {e}. Confira o perfil antes de tentar de novo.')
def achar_conta():
    if ANTIGA:
        eu=chamar('me',fields='user_id,username');eu=eu['data'][0] if isinstance(eu.get('data'),list) else eu
        contas=[(eu.get('user_id'),eu.get('username'))]
    else:contas=[(c['id'],c.get('username')) for c in chamar('me/assigned_instagram_accounts',fields='id,username',limit=100).get('data',[])]
    for i,u in contas:
        if u==CONTA:return i
    parar(f"Esta chave nao da acesso ao @{CONTA}. Contas encontradas: {', '.join('@'+str(u) for _,u in contas) or 'nenhuma'}. Nada foi publicado.")
def main():
    if len(sys.argv)!=3 or sys.argv[2] not in('testar','publicar'):parar('Uso: python publicar.py lei-01 testar|publicar')
    nome,modo=sys.argv[1:]
    if not nome.replace('-','').isalnum():parar('Nome de post invalido.')
    if not TOKEN:parar('Falta o segredo IG_TOKEN no GitHub.')
    try:post=json.load(open(f'posts/{nome}.json',encoding='utf-8'))
    except FileNotFoundError:parar(f'Nao achei posts/{nome}.json')
    legenda=post['legenda']
    if len(legenda)>2200:parar('A legenda passa de 2200 caracteres.')
    ig=achar_conta();aviso(f'✅ Conectado em @{CONTA}')
    for m in chamar(f'{ig}/media',fields='caption,permalink',limit=50).get('data',[]):
        if (m.get('caption') or '').strip()==legenda.strip():parar(f"Este post ja esta no perfil: {m.get('permalink')}. Nada foi repetido.")
    base=os.environ.get('VIDEO_BASE') or f"https://raw.githubusercontent.com/{os.environ['GITHUB_REPOSITORY']}/{os.environ['GITHUB_SHA']}/videos"
    video=f"{base}/{urllib.parse.quote(post['video'])}"
    try:urllib.request.urlopen(urllib.request.Request(video,method='HEAD'),timeout=60).close()
    except OSError:parar('O video nao abre por link publico. O repositorio precisa ser publico.')
    d=dict(media_type='REELS',video_url=video,caption=legenda,share_to_feed='true',is_ai_generated='true')
    if post.get('capa_ms') is not None:d['thumb_offset']=post['capa_ms']
    c=chamar(f'{ig}/media',d)['id'];aviso('✅ Video enviado. O Instagram esta processando...')
    for _ in range(45):
        s=chamar(c,fields='status_code,status')
        if s.get('status_code')=='FINISHED':break
        if s.get('status_code') in('ERROR','EXPIRED'):parar(f"O Instagram nao aceitou o video: {s.get('status')}")
        time.sleep(ESPERA)
    else:parar('O processamento demorou demais. Nada foi publicado.')
    if modo=='testar':return aviso('✅ Teste completo: o Instagram aceitou o video. **Nada foi publicado.**')
    p=chamar(f'{ig}/media_publish',dict(creation_id=c))['id']
    aviso(f"🎩 Publicado! {chamar(p,fields='permalink').get('permalink','Veja no perfil.')}")
main()
