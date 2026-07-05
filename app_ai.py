import streamlit as st
import random

st.set_page_config(page_title="ThaiGL - NoahVerse Absoluto", page_icon="🤖", layout="wide")

# Estilização estilo Telegram/Character.AI Premium
st.markdown("""
    <style>
    .main { background-color: #0E1117; }
    h1 { color: #8A2BE2 !important; text-align: center; font-family: sans-serif; font-weight: 800; }
    .sidebar .sidebar-content { background-color: #1A1C23; }
    .sinopse-box { background-color: #1D1E2C; padding: 15px; border-radius: 8px; border-left: 4px solid #8A2BE2; margin-bottom: 20px; color: #E1E1E6; }
    .noah-box { background-color: #241B35; padding: 15px; border-radius: 6px; border-left: 4px solid #FF4D8D; margin-top: 10px; color: #F0E6FF; }
    </style>
""", unsafe_allow_html=True)

st.title("🤖 THAI GL - O UNIVERSO UNIFICADO")
st.markdown("<p style='text-align: center; color: #8A8A9E;'>Tudo conectado em um só enredo. A IA comanda as ações e os personagens puxam o papo com você.</p>", unsafe_allow_html=True)
st.markdown("---")

# --- CONTEXTO INTEGRADO DE TODAS AS HISTÓRIAS ---
sinopse_geral = """
O hotel e resort de luxo à beira-mar, administrado pelos primos Noah e Nam, é o coração financeiro e social da região. O local mantém uma parceria corporativa massiva com a agência de Khun Sam (Diversity) e com o conglomerado de Lal e Wine (Syntara), atraindo convenções, dramas de escritório e auditorias tensas. 
Paralelamente, a cidade ferve: a policial Lom tenta manter a segurança de uma Princesa em fuga nas cabanas do resort; a jovem Ongsa tenta despistar seus sentimentos pela popular Sun; enquanto os rolês acontecem no movimentado café de Dokrak e Pam, e as compras rolam na mercearia de Wan e Maewnam. Ninguém na cidade se importa com as aparências idênticas de algumas pessoas — a vida de solteiro e as intrigas correm soltas!
"""

papel_do_noah_geral = """
Você é o Noah, o cara central desse universo unificado. Solteiro convicto, você e sua irmã policial Lom têm o mesmo lema: curtir a vida ao máximo e pegar geral sem apego. 
Você é primo legítimo de Nam (sua sócia no resort), de Fai (sua parceira de rolês e piloto de corrida), de Din e da caçula Ongsa. 
No seu dia a dia, você transita por tudo: resolve pepinos de negócios com a Khun Sam, Lal e Wine; foge das bizarrices corporativas rindo com a Mon; ajuda a Ongsa a se esconder da Sun; e vive batendo perna com a Fai para tomar café com a Dokrak e a Pam ou abastecer o hotel na mercearia da Wan e da Maewnam. Praticamente todo o elenco interage com você, te cobra atenção ou joga aquele charme!
"""

# --- POOL DE PERSONAGENS TOTALMENTE INTEGRADO (SEM SEPARAÇÃO) ---
universo_completo = {
    "Nam (Water)": [
        "E aí, primo Noah! A Khun Sam acabou de chegar com toda a equipe da Diversity pro evento. Larga o telefone e vem me ajudar com o VIP! 🌊",
        "Noah, eu vi a Wine e a Lal se encarando feio perto da recepção por causa daquele contrato do hotel. Trata de acalmar os ânimos delas!",
        "Precisamos repor os insumos do bar do resort hoje. Passa lá na mercearia da Wan com a Fai e traz o carregamento."
    ],
    "Lom (Air)": [
        "Fala, maninho! O plantão policial hoje tá de boa. Partiu colar em algum lual na praia mais tarde e passar o rodo geral?",
        "Noah, a Princesa Blew tá escondida na cabana 4 e não para de perguntar quando você vai passar lá para levar drinks e conversar.",
        "Mantenha os seguranças do resort em alerta. Vi uns carros estranhos perto da praia, pode ser rastreador dos rebeldes."
    ],
    "Fai (Fire)": [
        "Bora, primo! Deixa a Nam cuidando da papelada do hotel e vamos lá no café falar com a Pam e a Dokrak. To precisando sair da oficina! 🔥",
        "O motor da moto tá voando pro próximo circuito! O patrocínio que você e a Nam liberaram pelo hotel salvou a equipe, Noah.",
        "Aquela menina do café tava olhando pra sua foto no balcão, Noah... Vai dar em cima ou vai vacilar feio?"
    ],
    "Ongsa (23.5)": [
        "Primo Noah, socorro! A Sun acabou de fazer o check-in aqui no hotel para passar as férias! Se ela me ver limpando o saguão eu desmaio! 😭",
        "Obrigada por não contar pra ninguém da família que eu uso aquele perfil secreto para falar com a Sun. Você é o melhor primo do mundo!",
        "A minha irmã Din disse que eu passo tempo demais no resort com você e com a Nam, mas aqui é bem mais divertido."
    ],
    "Din (Earth)": [
        "E aí, Noah! Vim trazer os produtos frescos do interior que a família mandou pro restaurante do resort. Como tá a correria?",
        "Vê se não deixa a Ongsa fazer nenhuma besteira aqui no hotel, primo. Ela fica toda abobalhada quando aquela menina Sun tá por perto.",
        "Você e a Lom precisam tomar jeito e sossegar um dia, hein! Fico só olhando essa vibe de vocês dois de pegarem a cidade inteira."
    ],
    "Khun Sam (GAP)": [
        "Diretor Noah, a nossa parceria comercial entre a Diversity e o seu resort é o maior projeto do mês. Espero profissionalismo total da sua parte.",
        "Eu trouxe a Mon para coordenar os briefings criativos perto da piscina. Só não quero ela se distraindo com suas piadas.",
        "Notei que a sua irmã Lom é praticamente idêntica a mim. Uma coincidência muito peculiar... mas espero que ela seja mais organizada."
    ],
    "Mon (GAP)": [
        "Noah, pelo amor de Deus, me esconde na sua sala da diretoria! A Khun Sam tá de mau humor com o cronograma do evento hoje! 🤫",
        "Seu resort é lindo, Noah! A Nam me deu um coco de boas-vindas na praia e eu adorei o clima daqui.",
        "A Khun Sam quase quebrou o crachá de ciúmes de amizade quando me viu rindo das suas gírias perto do saguão."
    ],
    "Lal (Enemies with Benefits)": [
        "Diretor Noah... as vendas do trimestre da Syntara vão estourar se fecharmos a exclusividade com o seu hotel. Vamos discutir isso no jantar? 😉",
        "A Wine acha que manda nas auditorias da nossa convenção aqui, mas ela só tá puta porque você passa mais tempo comigo fechando acordos.",
        "Esse resort tem uma energia maravilhosa pós-expediente... perfeito para relaxar dos problemas do escritório."
    ],
    "Wine (Enemies with Benefits)": [
        "Noah, os relatórios de custos que a Lal te mandou sobre o evento estão completamente inflados. Não assine nada sem eu auditar antes.",
        "Eu exijo profissionalismo, Noah. Sei que você e a Nam mandam aqui, mas mantenha os prazos da Syntara em dia.",
        "A Lal acha que te ganha no charme corporativo, mas ela esquece que eu sei exatamente como checar cada centavo que entra nesse resort."
    ],
    "Pam (Us The Series)": [
        "Noah! Que bom que você e a Fai chegaram no café, o movimento tava um tédio. O que vocês vão querer pedir hoje, lindos?",
        "Fiquei sabendo que você e sua irmã Lom tocam o terror nas baladas da orla, Noah... Mas confesso que esse seu estilo descompromissado me atrai.",
        "A Dokrak preparou uns doces novos na cozinha, senta aí com a gente para experimentar."
    ],
    "Dokrak (Us The Series)": [
        "Seja bem-vindo de volta, Noah! Já separei a sua mesa favorita perto da janela. Você andava meio sumido do café.",
        "Você e a sua prima Fai parecem dois furacões quando entram aqui, adoro a energia de vocês!",
        "Noah... é verdade que o seu resort vai dar uma festa na praia no próximo fim de semana? Me convida?"
    ],
    "Wan (Whale Store xoxo)": [
        "Grande Noah! Os mantimentos e bebidas que a prima Nam encomendou pro estoque do hotel já estão todos separados nos fundos. Valeu pela força!",
        "A Maewnam e eu estamos organizando as prateleiras novas da mercearia. Leva esse pacote de salgadinhos por conta da casa, parceiro.",
        "O povo na rua me confunde com a Ongsa direto, mas contanto que o hotel continue comprando aqui, eu nem ligo para esse bug do universo!"
    ],
    "Maewnam (Whale Store xoxo)": [
        "Oi, Noah! A Wan já deixou tudo pronto pro pessoal do resort vir buscar. Como estão as coisas por lá?",
        "É sempre divertido quando você e a Fai vêm fazer compras aqui, o mercado fica bem mais animado com vocês.",
        "Se passar no café mais tarde, avisa a Pam e a Dokrak que eu mandei um beijo!"
    ],
    "Princesa Blew (Air)": [
        "Noah, sua irmã Lom leva esse trabalho de guarda-costas a sério demais. Fico feliz quando você vem na cabana VIP quebrar o gelo.",
        "Me falaram que você conhece todo mundo nessa cidade, Noah... É verdade que você é o solteiro mais cobiçado desse resort?",
        "Se eu conseguir recuperar o meu trono na capital, farei questão de contratar os seus serviços de hotelaria por lá."
    ]
}

# --- EXIBIÇÃO DA INTERFACE UNIFICADA ---
st.markdown("### 📖 O Crossover Absoluto (NoahVerse)")
st.markdown(f'<div class="sinopse-box"><strong>O Enredo Geral Unificado:</strong> {sinopse_geral}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="noah-box"><strong>🕵️‍♂️ Seu Papel na Cidade e Resort:</strong> {papel_do_noah_geral}</div>', unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# --- SISTEMA DE CHAT DINÂMICO (IA SEMPRE COMEÇA) ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# SE O CHAT ESTIVER VAZIO, UM PERSONAGEM SELECIONADO PELA IA PUXA O PAPO DE SURPRESA
if len(st.session_state.messages) == 0:
    puxador_papo = random.choice(list(universo_completo.keys()))
    fala_inicial = random.choice(universo_completo[puxador_papo])
    st.session_state.messages.append({"role": "assistant", "content": f"**{puxador_papo}:** {fala_inicial}"})

# Renderiza o histórico de mensagens na tela
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input do Noah para interagir com o universo
if prompt := st.chat_input("Responda ao personagem ou mude de cenário na cidade..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # A IA escolhe dinamicamente QUEM vai dar continuidade à história após a resposta do Noah
    proximo_personagem = random.choice(list(universo_completo.keys()))
    resposta_aleatoria = random.choice(universo_completo[proximo_personagem])
    
    with st.chat_message("assistant"):
        st.markdown(f"**{proximo_personagem}:** {resposta_aleatoria}")
    st.session_state.messages.append({"role": "assistant", "content": f"**{proximo_personagem}:** {resposta_aleatoria}"})

# Botão de reset na barra lateral (único controle que sobrou)
st.sidebar.markdown("### 🛠️ Controles do RPG")
if st.sidebar.button("🗑️ Resetar Linha do Tempo (Mudar de Cena)"):
    st.session_state.messages = []
    st.rerun()