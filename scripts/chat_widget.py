#!/usr/bin/env python3
"""Chat de contato por e-mail (site/chat/): tags com hash para as páginas e lista de cursos no chat.js.

O chat é um só para o site inteiro: cada página carrega /chat/chat.css e /chat/chat.js com um hash do
conteúdo na query string (muda o arquivo, muda a URL, o cache não segura versão velha). Os geradores
(gerar_matricula_presencial.py, gerar_checkout.py) importam tags() e atualizar_cursos(); as páginas
mantidas à mão (home, equipe, doação, agasalho, 404) são atualizadas por este script.

Desde 02/12/2026 o bloco leva também o convite da newsletter (site/newsletter/popup.js, feito à mão): toda página
com o chat carrega o arquivo, que decide sozinho se abre a janela (fora de matrícula, checkout, doação, cadastro,
políticas e outras línguas, não abre). Mudou o popup.js, rode este script e os geradores que usam tags().

Uso:  python3 scripts/chat_widget.py
Ordem completa quando o chat.js muda: gerar_matricula_presencial.py (reescreve a lista de cursos do
chat.js e gera a matrícula) → gerar_checkout.py → chat_widget.py (páginas manuais).
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

import cbfi
import minificar_css
from sincronizar_catalogo import FORA_DO_DOMINIO

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "site" / "chat"
URL = "/chat/"
PAGINAS_MANUAIS = ["site/index.html", "site/equipe.html", "site/doacao.html", "site/campanha-agasalho.html", "site/404.html", "site/historia/index.html"]
MARCA_INI = "/* chat:cursos"
MARCA_FIM = "/* /chat:cursos */"
MARCA_RESP_INI = "/* chat:respostas"
MARCA_RESP_FIM = "/* /chat:respostas */"
FAQ_HOME = RAIZ / "site" / "faq-home.json"
PADRAO_TAGS = re.compile(
    r'  <!-- Chat de contato por e-mail[^\n]*\n'
    r'  <link rel="stylesheet" href="/chat/chat(?:\.min)?\.css\?v=[0-9a-f]+">\n'
    r'  <script src="/chat/chat\.js\?v=[0-9a-f]+" defer></script>'
    r'(?:\n  <script src="/newsletter/popup\.js\?v=[0-9a-f]+" defer></script>)?'
)
# O convite da newsletter em janela (02/12/2026): vai junto do chat em toda página que o tem.
POPUP = RAIZ / "site" / "newsletter" / "popup.js"


def url(nome: str) -> str:
    """URL do arquivo com hash do conteúdo. CSS vai minificado; o .css fonte fica legível no repo."""
    arquivo = PASTA / nome
    if arquivo.suffix == ".css":
        arquivo = minificar_css.gerar_min(arquivo)
    return f"{URL}{arquivo.name}?v={hashlib.sha256(arquivo.read_bytes()).hexdigest()[:10]}"


def url_popup() -> str:
    """URL do convite da newsletter, com hash do conteúdo (site/newsletter/.htaccess deixa em cache por um ano)."""
    return f"/newsletter/popup.js?v={hashlib.sha256(POPUP.read_bytes()).hexdigest()[:10]}"


def tags() -> str:
    """As tags que toda página leva antes de </body> (CSS não bloqueia a primeira dobra; JS adiado): o chat e o
    convite da newsletter, que vem depois do chat para saber se ele está aberto."""
    return ('  <!-- Chat de contato por e-mail (site/chat/, scripts/chat_widget.py) -->\n'
            f'  <link rel="stylesheet" href="{url("chat.css")}">\n'
            f'  <script src="{url("chat.js")}" defer></script>\n'
            f'  <script src="{url_popup()}" defer></script>')


def aplicar(html: str) -> str:
    """Troca as tags existentes pelas atuais ou as insere antes de </body>."""
    novo = tags()
    if PADRAO_TAGS.search(html):
        return PADRAO_TAGS.sub(lambda m: novo, html, count=1)
    if "</body>" not in html:
        raise SystemExit("página sem </body>")
    return html.replace("</body>", novo + "\n</body>", 1)


# Quem emite o certificado dos cursos pagos é a escola (empresa ligada à filial, CNPJ próprio), não a
# filial. A FAQ que a escola publica diz "emitido pela Cruz Vermelha Brasileira"; no chat, a resposta
# nomeia a escola, como a FAQ da home e as páginas institucionais.
ESCOLA = "a escola, a O-CVB Filial Rio de Janeiro Ensino Ltda"
EMISSOR = re.compile(r"emitido pela Cruz Vermelha Brasileira(?: Rio de Janeiro)?(?: – Filial (?:do Estado do )?Rio de Janeiro)?")


def certificado_da_escola(resposta: str) -> str:
    """Troca o emissor do certificado pela escola. Idempotente."""
    nome = ESCOLA.split(", ", 1)[1]
    novo = EMISSOR.sub("emitido pela escola, " + nome, resposta)
    novo = re.sub(re.escape(nome) + r"(?= [a-zà-ú])", nome + ",", novo)
    return novo.replace(nome + ", instituição reconhecida",
                        nome + ", empresa ligada à Cruz Vermelha Brasileira Rio de Janeiro, instituição reconhecida")


def atualizar_cursos(cursos: list[dict]) -> bool:
    """Reescreve a lista de cursos do chat.js entre os marcadores. Devolve True se mudou.

    Cada curso leva a ficha (carga horária, escolaridade, valor) e as perguntas frequentes que a
    escola publica. O chat mostra a ficha assim que a pessoa escolhe o curso e oferece as perguntas
    como botões: a resposta é sempre a que a escola escreveu, sem o chat ter de adivinhar o que
    a pessoa quis dizer.
    """
    arquivo = PASTA / "chat.js"
    js = arquivo.read_text(encoding="utf-8")
    a = js.index(MARCA_INI)
    a = js.index("*/", a) + len("*/")
    b = js.index(MARCA_FIM)
    j = lambda v: json.dumps(v, ensure_ascii=False)
    linhas = []
    for c in cursos:
        campos = [f"slug: {j(c['slug'])}", f"nome: {j(c['nome'])}"]
        for chave in ("carga", "escolaridade", "valor", "descricao"):
            if c.get(chave):
                campos.append(f"{chave}: {j(c[chave])}")
        if c.get("faq"):
            duvidas = ",\n".join(
                f"        {{ p: {j(q['pergunta'])}, r: {j(certificado_da_escola(q['resposta']))} }}" for q in c["faq"])
            campos.append("faq: [\n" + duvidas + "\n      ]")
        linhas.append("    { " + ", ".join(campos) + " }")
    novo = js[:a] + "\n  var CURSOS = [\n" + ",\n".join(linhas) + "\n  ];\n  " + js[b:]
    if novo == js:
        return False
    arquivo.write_text(novo, encoding="utf-8")
    return True


def atualizar_respostas() -> bool:
    """Leva para o chat.js as respostas da FAQ da home marcadas com "chat". Devolve True se mudou.

    A marca fica no próprio site/faq-home.json (`"chat": ["voluntariado"]`): quem edita a FAQ vê,
    na mesma linha, em que assunto do chat aquela resposta se oferece. O chat mostra as perguntas
    como botões, então a resposta é sempre a que foi escrita e revisada — nada é interpretado.
    """
    dados = json.loads(FAQ_HOME.read_text(encoding="utf-8"))
    itens = [q for g in dados["grupos"] for q in g["perguntas"] if q.get("chat")]
    arquivo = PASTA / "chat.js"
    js = arquivo.read_text(encoding="utf-8")
    a = js.index(MARCA_RESP_INI)
    a = js.index("*/", a) + len("*/")
    b = js.index(MARCA_RESP_FIM)
    j = lambda v: json.dumps(v, ensure_ascii=False)
    # "rotulo" é o texto curto do botão; "p" é a pergunta completa, que vai na conversa. A pergunta
    # da página carrega o nome completo da filial, que num botão de celular vira três linhas.
    # "rc" é a resposta que vale até a turma do CBFI ("ate", AAAA-MM-DD; scripts/cbfi.py): o chat escolhe pela data.
    def turma(q: dict) -> str:
        if not (q.get("resposta_cbfi") and cbfi.aberto()):
            return ""
        return f", rc: {j(q['resposta_cbfi'])}, ate: {j(cbfi.DATA_ISO)}"
    linhas = [f"    {{ assuntos: {j(q['chat'])}, rotulo: {j(q.get('chatRotulo') or q['pergunta'])}, "
              f"p: {j(q['pergunta'])}, r: {j(q['resposta'])}{turma(q)} }}" for q in itens]
    novo = js[:a] + "\n  var RESPOSTAS = [\n" + ",\n".join(linhas) + "\n  ];\n  " + js[b:]
    if novo == js:
        return False
    arquivo.write_text(novo, encoding="utf-8")
    return True


def conferir_fora_do_dominio() -> None:
    """Curso que só a plataforma da escola vende (FORA_DO_DOMINIO) não aparece no chat do site, nem na lista de
    cursos nem numa resposta. Sem isso, um chat.js antigo ou uma FAQ copiada traria a Micropigmentação de volta."""
    js = (PASTA / "chat.js").read_text(encoding="utf-8").lower()
    nomes = {"micropigmentacao-labial": "micropigmentação"}
    achados = [slug for slug in FORA_DO_DOMINIO if slug in js or nomes.get(slug, slug) in js]
    if achados:
        raise SystemExit(f"site/chat/chat.js cita curso fora do domínio da filial ({', '.join(achados)}): rode "
                         "gerar_matricula_presencial.py (lista de cursos) e confira a site/faq-home.json")


def main() -> int:
    if atualizar_respostas():
        print("atualizado site/chat/chat.js (respostas da FAQ)")
    conferir_fora_do_dominio()
    for caminho in PAGINAS_MANUAIS:
        p = RAIZ / caminho
        if not p.exists():
            print(f"  ! não existe: {caminho}", file=sys.stderr)
            continue
        html = p.read_text(encoding="utf-8")
        novo = aplicar(html)
        if novo != html:
            p.write_text(novo, encoding="utf-8")
            print(f"atualizado {caminho}")
        else:
            print(f"sem mudança {caminho}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
