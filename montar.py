# Gera index.html a partir de texto.txt: python3 montar.py
import html, datetime, zoneinfo
t = open('texto.txt', encoding='utf-8').read().strip('\n')
q = datetime.datetime.now(zoneinfo.ZoneInfo('America/Sao_Paulo')).strftime('%d/%m/%Y %H:%M')
open('index.html', 'w', encoding='utf-8').write('''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Texto</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:20px;color:#222;background:#fff}
header{display:flex;gap:16px;align-items:center;position:sticky;top:0;background:#fff;padding:10px 0}
button{font:inherit;font-weight:600;padding:10px 22px;border:0;border-radius:8px;background:#1f5f8b;color:#fff;cursor:pointer}
small{color:#666}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit;border:1px solid #ddd;border-radius:8px;padding:16px;margin:8px 0}</style></head>
<body><header><button id="b">Copiar</button><small>Atualizado em ''' + q + '''</small></header>
<pre id="t">''' + html.escape(t) + '''</pre>
<script>
const b=document.getElementById('b'),t=document.getElementById('t');
b.onclick=async()=>{let ok=false;
try{await navigator.clipboard.writeText(t.textContent);ok=true}catch(e){
const a=document.createElement('textarea');a.value=t.textContent;document.body.append(a);a.select();
try{ok=document.execCommand('copy')}catch(e){}a.remove()}
b.textContent=ok?'Copiado ✓':'Selecione e use Ctrl+C';setTimeout(()=>b.textContent='Copiar',2500)};
</script></body></html>
''')
