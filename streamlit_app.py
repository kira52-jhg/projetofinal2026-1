import streamlit as st
from urllib.parse import quote_plus
from datetime import datetime

# ==========================================
# CONFIGURAÇÕES DA PÁGINA
# ==========================================

st.set_page_config(
    page_title="LOREVERSE",
    page_icon="🌌",
    layout="wide"
)

# ==========================================
# ESTILO VISUAL
# ==========================================

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800&family=Rajdhani:wght@400;500;600;700&display=swap');

    .stApp {
        background: linear-gradient(135deg, #050b18, #0a1930, #101f3d);
        color: #e6f3ff;
        font-family: 'Rajdhani', sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Orbitron', sans-serif !important;
        color: #65c7ff !important;
    }

    p, label, li {
        color: #d3e8ff;
        font-size: 17px;
    }

    section[data-testid="stSidebar"] {
        background: #071426;
        border-right: 1px solid #164b78;
    }

    section[data-testid="stSidebar"] h1 {
        color: #65c7ff !important;
    }

    div.stButton > button {
        background: linear-gradient(90deg, #1261a0, #258bd1);
        color: white;
        border: 1px solid #65c7ff;
        border-radius: 10px;
        font-weight: bold;
    }

    div.stButton > button:hover {
        background: #65c7ff;
        color: #06101e;
        border: 1px solid white;
    }

    div[data-testid="stLinkButton"] a {
        background: linear-gradient(90deg, #1261a0, #258bd1);
        color: white;
        border: 1px solid #65c7ff;
        border-radius: 10px;
    }

    div[data-testid="stLinkButton"] a:hover {
        background: #65c7ff;
        color: #06101e;
    }

    div[data-testid="stExpander"] {
        background: #0b1e35;
        border: 1px solid #164b78;
        border-radius: 10px;
    }

    div[data-testid="stAlert"] {
        background-color: #102b49;
        border: 1px solid #258bd1;
    }

    .banner {
        background: linear-gradient(120deg, #071426, #123d68, #071426);
        border: 1px solid #258bd1;
        border-radius: 18px;
        padding: 45px 25px;
        text-align: center;
        margin-bottom: 25px;
        box-shadow: 0 0 25px #1261a044;
    }

    .banner h1 {
        font-size: 45px;
        letter-spacing: 5px;
        color: #8bd8ff !important;
    }

    .banner p {
        font-size: 20px;
        color: #d3e8ff;
    }

    .card {
        background: #0b1e35;
        border: 1px solid #164b78;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 15px;
    }

    .card h3 {
        color: #65c7ff !important;
    }

    .footer {
        text-align: center;
        color: #7da9ce;
        padding: 25px;
        margin-top: 40px;
        border-top: 1px solid #164b78;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# BANCO DE DADOS INICIAL
# ==========================================

jogos = {
    "Five Nights at Freddy's": {
        "descricao": "Uma franquia de terror que esconde mistérios envolvendo animatrônicos, desaparecimentos e acontecimentos em uma pizzaria.",
        "categoria": "Terror e mistério",
        "personagens": [
            "Freddy Fazbear",
            "Bonnie",
            "Chica",
            "Foxy",
            "William Afton"
        ],
        "teorias": [
            "Os mistérios envolvendo William Afton",
            "A verdadeira história dos animatrônicos",
            "Os acontecimentos da família Afton"
        ],
        "ano": "2014"
    },

    "Minecraft": {
        "descricao": "Um universo aberto cheio de criaturas, dimensões, estruturas misteriosas e histórias escondidas.",
        "categoria": "Aventura e sobrevivência",
        "personagens": [
            "Steve",
            "Alex",
            "Enderman",
            "Herobrine",
            "Ender Dragon"
        ],
        "teorias": [
            "A origem dos Endermans",
            "O mistério das cidades antigas",
            "A teoria sobre Herobrine"
        ],
        "ano": "2011"
    },

    "Poppy Playtime": {
        "descricao": "Um jogo de terror ambientado em uma fábrica de brinquedos abandonada, repleta de segredos.",
        "categoria": "Terror e investigação",
        "personagens": [
            "Huggy Wuggy",
            "Mommy Long Legs",
            "CatNap",
            "Poppy",
            "The Prototype"
        ],
        "teorias": [
            "O verdadeiro objetivo do Prototype",
            "O que aconteceu com os funcionários?",
            "Os segredos da Playtime Co."
        ],
        "ano": "2021"
    },

    "Doors": {
        "descricao": "Um jogo de terror em que o jogador precisa explorar ambientes e sobreviver a entidades misteriosas.",
        "categoria": "Terror e sobrevivência",
        "personagens": [
            "Rush",
            "Ambush",
            "Seek",
            "Figure",
            "Screech"
        ],
        "teorias": [
            "A origem das entidades",
            "Os mistérios do Hotel",
            "O significado das portas"
        ],
        "ano": "2022"
    },

    "Hollow Knight": {
        "descricao": "Uma aventura em um reino subterrâneo chamado Hallownest, marcado por mistérios e uma antiga infecção.",
        "categoria": "Aventura e exploração",
        "personagens": [
            "The Knight",
            "Hornet",
            "The Pale King",
            "The Radiance",
            "Quirrel"
        ],
        "teorias": [
            "A origem da infecção",
            "Os segredos do Pale King",
            "A história dos Vessel"
        ],
        "ano": "2017"
    }
}


# ==========================================
# MENU LATERAL
# ==========================================

with st.sidebar:
    st.title("🌌 LOREVERSE")
    st.caption("Explore universos desconhecidos.")

    st.divider()

    pagina = st.radio(
        "NAVEGAÇÃO",
        [
            "Início",
            "Catálogo de Jogos",
            "Central de Vídeos",
            "Teorias",
            "Quiz",
            "Sobre"
        ]
    )

    st.divider()
    st.caption("Projeto Final 2026")
    st.caption("GRACE ICMC USP")


# ==========================================
# INÍCIO
# ==========================================

if pagina == "Início":

    st.markdown("""
    <div class="banner">
        <h1>LOREVERSE</h1>
        <p>Todo jogo tem uma história. A gente só conta a que ninguém te contou.</p>
    </div>
    """, unsafe_allow_html=True)

    st.header("🌌 Bem-vindo ao LOREVERSE!")

    st.write("""
    Você está entrando em um universo dedicado aos mistérios,
    histórias e teorias escondidas nos seus jogos favoritos.

    Aqui você pode explorar histórias, conhecer personagens,
    descobrir curiosidades e encontrar conteúdos feitos por fãs.
    """)

    st.divider()

    st.subheader("🎮 Explore nosso universo")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            <h3>📚 Biblioteca</h3>
            <p>Explore as histórias e os universos dos jogos.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <h3>🔎 Teorias</h3>
            <p>Descubra interpretações e mistérios escondidos.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            <h3>🎥 Vídeos</h3>
            <p>Encontre vídeos sobre histórias e teorias.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("⭐ Jogos disponíveis")

    colunas = st.columns(3)

    for i, nome in enumerate(jogos.keys()):
        with colunas[i % 3]:
            st.info(nome)


# ==========================================
# CATÁLOGO DE JOGOS
# ==========================================

elif pagina == "Catálogo de Jogos":

    st.header("🛒 Catálogo de Jogos")

    st.write("""
    Pesquise jogos nas principais plataformas digitais
    e encontre opções para conhecer novos universos.
    """)

    plataforma = st.selectbox(
        "Escolha uma plataforma:",
        [
            "Google Play Store",
            "Steam",
            "Epic Games Store"
        ]
    )

    pesquisa_jogo = st.text_input(
        "Qual jogo você deseja encontrar?",
        placeholder="Ex: Minecraft, Roblox, FNAF..."
    )

    if st.button("Pesquisar jogo", use_container_width=True):

        if pesquisa_jogo.strip():

            termo = quote_plus(pesquisa_jogo.strip())

            if plataforma == "Google Play Store":
                link = (
                    "https://play.google.com/store/search?q="
                    + termo + "&c=apps"
                )

            elif plataforma == "Steam":
                link = (
                    "https://store.steampowered.com/search/?term="
                    + termo
                )

            else:
                link = (
                    "https://store.epicgames.com/pt-BR/browse?q="
                    + termo
                )

            st.success("Sua pesquisa está pronta!")

            st.link_button(
                "🔎 Encontrar jogo na " + plataforma,
                link,
                use_container_width=True
            )

        else:
            st.warning("Digite o nome de um jogo para pesquisar.")

    st.divider()

    st.subheader("🌐 Acesse as plataformas")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### Google Play")
        st.write("Jogos disponíveis para dispositivos Android.")
        st.link_button(
            "Acessar Play Store",
            "https://play.google.com/store/games"
        )

    with col2:
        st.markdown("### Steam")
        st.write("Explore jogos para computador.")
        st.link_button(
            "Acessar Steam",
            "https://store.steampowered.com/"
        )

    with col3:
        st.markdown("### Epic Games")
        st.write("Descubra jogos e lançamentos.")
        st.link_button(
            "Acessar Epic Games",
            "https://store.epicgames.com/"
        )

    st.caption(
        "O LOREVERSE direciona você às pesquisas das lojas externas. "
        "Não realiza compras nem armazena o catálogo dessas plataformas."
    )


# ==========================================
# CENTRAL DE VÍDEOS
# ==========================================

elif pagina == "Central de Vídeos":

    st.header("🎥 Central de Vídeos")

    st.write("""
    Encontre vídeos sobre histórias, teorias, explicações,
    curiosidades e mistérios dos seus jogos favoritos.
    """)

    st.divider()

    st.subheader("🔎 Pesquisar vídeos")

    jogo_video = st.text_input(
        "Qual jogo você deseja pesquisar?",
        placeholder="Ex: FNAF, Minecraft, Poppy Playtime..."
    )

    canais = [
        "Todos os canais",
        "Goularte",
        "Core",
        "EuHipe",
        "Outros criadores"
    ]

    canal_escolhido = st.selectbox(
        "Escolha um canal:",
        canais
    )

    tipo_video = st.selectbox(
        "Tipo de conteúdo:",
        [
            "Lore completa",
            "Teorias",
            "Explicação da história",
            "Linha do tempo",
            "Curiosidades",
            "Mistérios"
        ]
    )

    if st.button("Pesquisar vídeos", use_container_width=True):

        if jogo_video.strip():

            termos = jogo_video.strip() + " " + tipo_video

            if canal_escolhido != "Todos os canais":
                termos += " " + canal_escolhido

            link_video = (
                "https://www.youtube.com/results?search_query="
                + quote_plus(termos)
            )

            st.success("Pesquisa pronta!")

            st.link_button(
                "▶️ Ver resultados no YouTube",
                link_video,
                use_container_width=True
            )

        else:
            st.warning("Digite o nome de um jogo para pesquisar.")

    st.divider()

    st.subheader("⭐ Criadores recomendados")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### Goularte")
        st.write("Pesquise vídeos e conteúdos do criador.")
        st.link_button(
            "Pesquisar Goularte",
            "https://www.youtube.com/results?search_query="
            + quote_plus("Goularte lore jogos")
        )

    with col2:
        st.markdown("### Core")
        st.write("Encontre vídeos e teorias sobre jogos.")
        st.link_button(
            "Pesquisar Core",
            "https://www.youtube.com/results?search_query="
            + quote_plus("Core lore jogos")
        )

    with col3:
        st.markdown("### EuHipe")
        st.write("Explore conteúdos e investigações.")
        st.link_button(
            "Pesquisar EuHipe",
            "https://www.youtube.com/results?search_query="
            + quote_plus("EuHipe lore jogos")
        )

    st.info(
        "As pesquisas abrem resultados do YouTube. "
        "Os vídeos e canais são disponibilizados pela própria plataforma."
    )

# ==========================================
# TEORIAS
# ==========================================

elif pagina == "Teorias":

    st.header("🔎 Central de Teorias")

    st.write("""
    Nem tudo é o que parece nos jogos.
    Explore teorias, interpretações e mistérios
    que fazem os fãs questionarem cada detalhe.
    """)

    jogo_teoria = st.selectbox(
        "Escolha um jogo:",
        list(jogos.keys())
    )

    st.divider()

    st.subheader("Teorias sobre " + jogo_teoria)

    for teoria in jogos[jogo_teoria]["teorias"]:

        with st.expander("🧩 " + teoria):

            st.write(
                "Pesquise mais sobre essa teoria e descubra "
                "as diferentes interpretações dos fãs."
            )

            link = (
                "https://www.google.com/search?q="
                + quote_plus(teoria + " " + jogo_teoria)
            )

            st.link_button(
                "Pesquisar teoria",
                link
            )

    st.divider()

    st.subheader("💭 Pesquise sua própria teoria")

    pesquisa_teoria = st.text_input(
        "Digite uma teoria ou mistério:",
        placeholder="Ex: Qual é a origem do personagem?"
    )

    if st.button("Buscar teoria"):

        if pesquisa_teoria.strip():

            link = (
                "https://www.google.com/search?q="
                + quote_plus(pesquisa_teoria + " teoria jogo")
            )

            st.link_button(
                "Ver resultados da pesquisa",
                link
            )

        else:
            st.warning("Digite algo para pesquisar.")


# ==========================================
# QUIZ - PESQUISA DE QUESTIONÁRIOS
# ==========================================

elif pagina == "Quiz":

    st.header("🧠 Central de Quizzes")

    st.write("""
    Teste seus conhecimentos sobre jogos, personagens,
    histórias e mistérios!
    """)

    st.info(
        "Encontre quizzes criados por outros fãs e descubra "
        "o quanto você conhece seus jogos favoritos."
    )

    st.divider()

    st.subheader("🔎 Pesquisar quizzes")

    pesquisa_quiz = st.text_input(
        "O que você deseja encontrar?",
        placeholder="Ex: Quiz de FNAF, Minecraft, Roblox..."
    )

    categoria_quiz = st.selectbox(
        "Categoria:",
        [
            "Todas",
            "Five Nights at Freddy's",
            "Minecraft",
            "Poppy Playtime",
            "Doors",
            "Hollow Knight",
            "Outros jogos"
        ]
    )

    if st.button("Pesquisar quizzes", use_container_width=True):

        if pesquisa_quiz.strip():
            termos = pesquisa_quiz.strip() + " quiz"
        elif categoria_quiz != "Todas":
            termos = categoria_quiz + " quiz"
        else:
            termos = "quiz de jogos"

        if categoria_quiz != "Todas":
            termos += " " + categoria_quiz

        link_quiz = (
            "https://www.google.com/search?q="
            + quote_plus(termos + " site:quiz.com")
        )

        st.success("Pesquisa preparada!")

        st.link_button(
            "🧩 Encontrar quizzes",
            link_quiz,
            use_container_width=True
        )

    st.divider()

    st.subheader("🌐 Acesse o site Quiz")

    st.write("""
    Visite a plataforma para encontrar questionários
    e desafios sobre diferentes assuntos.
    """)

    st.link_button(
        "Acessar Quiz",
        "https://quiz.com/",
        use_container_width=True
    )

    st.caption(
        "Os quizzes são disponibilizados por plataformas externas. "
        "O LOREVERSE não hospeda nem armazena esses questionários."
    )


# ==========================================
# SOBRE
# ==========================================

elif pagina == "Sobre":

    st.header("🌌 Sobre o LOREVERSE")

    st.write("""
    O LOREVERSE é um projeto desenvolvido por estudantes
    do Curso de Programação Web da USP, com o objetivo
    de criar um espaço dedicado aos apaixonados
    pelo universo dos jogos.
    """)

    st.divider()

    st.subheader("🎯 Nosso objetivo")

    st.write("""
    Estamos concluindo o curso da USP e queremos criar
    um local confortável para os "nerds", onde todos
    possam explorar histórias, descobrir mistérios,
    pesquisar teorias e compartilhar seu interesse
    pelo universo dos games.
    """)

    st.divider()

    st.subheader("💻 Desenvolvedoras")

    col1, col2 = st.columns(2)

    with col1:
        st.info("**Beah**")

    with col2:
        st.info("**Sasah**")

    st.divider()

    st.subheader("💙 Nossa essência")

    st.write("""
    Acreditamos que os jogos vão muito além de jogar:
    cada universo possui histórias, personagens,
    mistérios e detalhes esperando para serem descobertos.
    """)

    st.subheader("Nossa frase")

    st.info(
        "Todo jogo tem uma história. A gente só conta a que ninguém te contou."
    )


# ==========================================
# RODAPÉ
# ==========================================

st.markdown("""
<div class="footer">
    <p>🌌 LOREVERSE — Todo jogo tem uma história.</p>
    <p>Projeto desenvolvido por Beah e Sasah.</p>
    <p>© 2026 — Todos os direitos reservados.</p>
</div>
""", unsafe_allow_html=True)