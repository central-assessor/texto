# Gera index.html a partir dos .txt: python3 montar.py
import html, datetime, zoneinfo
PARTES = [
  ('1. Instruções do agente', 'Colar no campo Instruções, no lugar de todo o texto atual.', 'texto.txt'),
  ('2. Habilidade: nome', 'Em Skills, criar uma habilidade em branco.', 'habilidade_nome.txt'),
  ('3. Habilidade: descrição', '', 'habilidade_descricao.txt'),
  ('4. Habilidade: conteúdo', 'Colar nas instruções da habilidade.', 'habilidade_conteudo.txt'),
]
PADRAO = [
  ('1. Instruções do agente (modelo padrão)', 'Colar no campo Instruções do Agente Standard.', 'padrao_instrucoes.txt'),
  ('2. Roteiro de revisão', 'Não colar no agente: baixar o arquivo pelo link acima e anexar em cada conversa, junto com o laudo.', 'roteiro_revisao.txt'),
]
q = datetime.datetime.now(zoneinfo.ZoneInfo('America/Sao_Paulo')).strftime('%d/%m/%Y %H:%M')
def gerar(saida, partes, topo):
  corpo = ''
  for tit, dica, arq in partes:
      t = open(arq, encoding='utf-8').read().strip('\n')
      corpo += f'<section><header><button>Copiar</button><div><h2>{html.escape(tit)}</h2><small>{html.escape(dica)} {len(t)} caracteres</small></div></header>\n<pre>{html.escape(t)}</pre></section>\n'
  open(saida, 'w', encoding='utf-8', newline='\n').write('''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Texto</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:20px;color:#222;background:#fff}
header{display:flex;gap:16px;align-items:center;position:sticky;top:0;background:#fff;padding:10px 0}
h2{font-size:17px;margin:0}section{margin:20px 0 32px}
button{font:inherit;font-weight:600;padding:10px 22px;border:0;border-radius:8px;background:#1f5f8b;color:#fff;cursor:pointer;flex:none}
small{color:#666}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:14px/1.5 system-ui,sans-serif;border:1px solid #ddd;border-radius:8px;padding:16px;margin:4px 0;max-height:420px;overflow:auto}</style></head>
<body><small>Atualizado em ''' + q + ''' · versão 2.9</small>
''' + topo + corpo + '''<script>
document.querySelectorAll('section').forEach(s=>{const b=s.querySelector('button'),t=s.querySelector('pre');
b.onclick=async()=>{let ok=false;
try{await navigator.clipboard.writeText(t.textContent);ok=true}catch(e){
const a=document.createElement('textarea');a.value=t.textContent;document.body.append(a);a.select();
try{ok=document.execCommand('copy')}catch(e){}a.remove()}
b.textContent=ok?'Copiado ✓':'Selecione e use Ctrl+C';setTimeout(()=>b.textContent='Copiar',2500)}});
</script></body></html>
''')
gerar('index.html', PARTES, '''<p><b><a href="padrao.html">Textos para o modelo padrão (Agente Standard)</a></b></p>
<p><a href="Decisoes_motivos_2026-12-18.xlsx" download>Baixar a planilha de decisões dos motivos (18/12/2026)</a></p>
''')
gerar('padrao.html', PADRAO, '''<p><b>Textos para o modelo padrão (Agente Standard)</b> · <a href="index.html">voltar aos textos do agente original</a></p>
<p><a href="roteiro_revisao.txt" download>Baixar o roteiro_revisao.txt</a></p>
''')
gerar('issue.html', [
  ('Resposta de 29/12/2026', '', 'issue_resposta.txt'),
  ('1. Título', '', 'issue_titulo.txt'),
  ('2. Situação de erro', '', 'issue_situacao.txt'),
  ('3. Detalhe do erro', '', 'issue_detalhe.txt'),
], '<p><b>Textos da issue</b></p>\n')
gerar('respostas.html', [('Linhas para colar', '', 'respostas.txt')], '<p><a href="respostas.txt" download>Baixar o arquivo</a></p>\n')
