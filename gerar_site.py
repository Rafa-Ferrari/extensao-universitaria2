
from pathlib import Path
from html import escape

# Localização dos arquivos
pasta = Path(__file__).parent

# Conteúdo educativo do site
violencias = [
    {
        "nome": "Violência física",
        "descricao": "Qualquer conduta que ofenda a integridade ou a saúde corporal da mulher."
    },
    {
        "nome": "Violência psicológica",
        "descricao": "Ações que causem dano emocional, diminuição da autoestima, ameaças, humilhações ou controle."
    },
    {
        "nome": "Violência sexual",
        "descricao": "Condutas que constranjam a mulher a presenciar, manter ou participar de relação sexual sem consentimento."
    },
    {
        "nome": "Violência patrimonial",
        "descricao": "Retenção, subtração ou destruição de documentos, bens e recursos econômicos."
    },
    {
        "nome": "Violência moral",
        "descricao": "Condutas como calúnia, difamação e injúria."
    }
]

# Criar os cartões automaticamente
cartoes = ""

for violencia in violencias:
    nome = escape(violencia["nome"])
    descricao = escape(violencia["descricao"])

    cartoes += f"""
        <article class="cartao">
            <h3>{nome}</h3>
            <p>{descricao}</p>
        </article>
    """

# Conteúdo HTML
html = f"""<!DOCTYPE html>
<html lang="pt-BR">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Site educativo sobre prevenção da violência doméstica e direitos das mulheres.">

    <title>Vozes que Protegem</title>

    <link rel="stylesheet" href="style.css">
</head>

<body>

    <header>
        <div class="logo">Vozes que Protegem</div>

        <nav>
            <a href="#inicio">Início</a>
            <a href="#violencia">Tipos de violência</a>
            <a href="#direitos">Direitos</a>
            <a href="#ajuda">Onde buscar ajuda</a>
            <a href="#sobre">Projeto</a>
        </nav>
    </header>

    <main>

        <section class="inicio" id="inicio">
            <p class="subtitulo">INFORMAÇÃO TAMBÉM É PROTEÇÃO</p>

            <h1>Você não está sozinha!</h1>

            <p>
                Conhecer os sinais da violência doméstica,
                seus direitos e os caminhos para buscar ajuda
                é um passo importante para a proteção.
            </p>

            <a href="#violencia" class="botao">
                Conheça seus direitos
            </a>
        </section>

        <section id="violencia">
            <h2>Conheça os tipos de violência</h2>

            <p class="introducao">
                A violência doméstica pode acontecer de diferentes
                formas. Conheça os cinco tipos previstos na
                Lei Maria da Penha.
            </p>

            <div class="cartoes">
                {cartoes}
            </div>
        </section>

        <section class="direitos" id="direitos">
            <h2>Conheça seus direitos</h2>

            <div class="conteudo">
                <h3>Lei Maria da Penha</h3>

                <p>
                    A Lei nº 11.340/2006 estabelece mecanismos
                    para prevenir e combater a violência
                    doméstica e familiar contra a mulher.
                </p>

                <p>
                    Entre as medidas previstas estão mecanismos
                    de proteção e atendimento às mulheres
                    em situação de violência.
                </p>
            </div>
        </section>

        <section class="ajuda" id="ajuda">
            <h2>Onde buscar ajuda?</h2>

            <p>
                Existem serviços gratuitos de orientação
                e atendimento.
            </p>

            <div class="cartoes">
                <article class="cartao contato">
                    <h3>Disque 180</h3>
                    <p>
                        Central de Atendimento à Mulher.
                        Oferece orientação e recebe denúncias.
                    </p>
                </article>

                <article class="cartao contato">
                    <h3>Polícia Militar – 190</h3>
                    <p>
                        Ligue em situações de emergência
                        ou perigo imediato.
                    </p>
                </article>
            </div>

            <p class="aviso">
                Se você estiver em perigo imediato,
                procure um local seguro e acione a emergência.
            </p>
        </section>

        <section id="sobre">
            <h2>Sobre o projeto</h2>

            <div class="conteudo">
                <p>
                    O Vozes que Protegem é um projeto de extensão
                    universitária que utiliza a tecnologia como
                    ferramenta de informação, conscientização
                    e prevenção da violência doméstica.
                </p>

                <p>
                    Curso: Análise e Desenvolvimento de Sistemas.
                </p>
            </div>
        </section>

    </main>

    <footer>
        <h3>Vozes que Protegem</h3>
        <p>Informação também é proteção.</p>
        <p>Projeto de extensão universitária.</p>
    </footer>

</body>
</html>
"""

# Gerar o arquivo HTML
arquivo = pasta / "index.html"
arquivo.write_text(html, encoding="utf-8")

print("Site gerado com sucesso!")
print(f"Arquivo criado em: {arquivo}")
