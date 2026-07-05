import streamlit as st
import random

st.set_page_config(page_title="ThaiGL Crossover - NoahVerse V2", page_icon="🤖", layout="wide")

# Estilização Premium do Universo Unificado
st.markdown("""
    <style>
    .main { background-color: #0E1117; }
    h1 { color: #8A2BE2 !important; text-align: center; font-family: sans-serif; font-weight: 800; }
    .sidebar .sidebar-content { background-color: #1A1C23; }
    .sinopse-box { background-color: #1D1E2C; padding: 15px; border-radius: 8px; border-left: 4px solid #8A2BE2; margin-bottom: 20px; color: #E1E1E6; }
    .noah-box { background-color: #241B35; padding: 15px; border-radius: 6px; border-left: 4px solid #FF4D8D; margin-top: 10px; color: #F0E6FF; }
    </style>
""", unsafe_allow_html=True)

st.title("🤖 THAI GL - O CROSSOVER DEFINITIVO")
st.markdown("<p style='text-align: center; color: #8A8A9E;'>NoahVerse Alinhado: Vida de solteiro, parcerias de negócios e o rolê completo com os primos.</p>", unsafe_allow_html=True)
st.markdown("---")

# --- CONTEXTO GERAL DO UNIVERSO ---
sinopse_geral = """
O hotel e resort de luxo administrado pelos primos Noah e Nam é o coração da cidade. O local tem parceria fixa com a grande empresa de Khun Sam, trazendo convenções e misturando o mundo corporativo com a rotina local. Por aqui, ninguém liga para as semelhanças físicas idênticas entre algumas moradoras e hóspedes; a vida segue animada entre o trabalho, os rolês no café, as compras no mercado e a curtição.
"""

papel_do_noah_geral = """
Você é o parceiro de negócios da sua prima Nam na gerência do resort. Solteiro convicto, você e sua irmã policial, a Lom, têm o mesmo lema: curtir a vida e passar o rodo geral sem apego. 
Você é primo de sangue da Nam, da Fai, da Din e da Ongsa (que são irmãs). No dia a dia, você e a Fai estão sempre batendo perna pela cidade: vão tomar café com a Dokrak e a Pam, e fazer compras no mercado da Wan e da namorada dela, Maewnam. Quase todas as garotas do circuito dão em cima de você ou tentam chamar sua atenção quando você passa!
"""

# --- BANCO DE DADOS ATUALIZADO E TOTALMENTE CORRIGIDO ---
personagens_crossover = {
    "Sua Família e o Resort": {
        "Nam / Apo (Water)": {
            "Atriz": "Engfa Waraha", "Contexto": "Sua prima de sangue e sócia na administração do hotel. Adora te zoar pelo seu estilo descontraído de solteiro.",
            "Respostas": [
                "E aí, primo! Os executivos da Khun Sam acabaram de chegar pro evento. Larga o telefone e vem me ajudar a conferir as reservas! 🌊",
                "Noah, eu vi você de papo furado com uma das hóspedes no saguão. Você e a Lom não mudam nunca, né? É só curtição.",
                "Precisamos repor o estoque de bebidas do bar do hotel. Passa no mercado da Wan mais tarde com a Fai e resolve isso para mim."
            ]
        },
        "Lom / Vayo (Air)": {
            "Atriz": "Freen Sarocha", "Contexto": "Sua irmã caçula, policial destemida. Tem a mesma vibe desapegada que você e te apoia em tudo.",
            "Respostas": [
                "Fala, maninho! Hoje o plantão tá tranquilo. Bora dar uma volta mais tarde e ver quem a gente conhece de novo por aí?",
                "Noah, a Princesa Blew tá hospedada na área VIP do resort de vocês. Fica de olho para ninguém estranhar ela e a Mon circulando juntas por aí.",
                "Você e a Fai no café de novo? Vocês não saem de lá, hein. Me traz um expresso se passar por lá."
            ]
        },
        "Fai / Atchima (Fire)": {
            "Atriz": "Namneung Milin", "Contexto": "Sua prima de pavio curto. É sua parceira oficial de rolês pela cidade e ama ir ao café com você.",
            "Respostas": [
                "Bora, primo! Deixa o hotel aí com a Nam um pouquinho e vamos lá no café falar com a Pam e a Dokrak. To precisando relaxar! 🔥",
                "Noah, a Wan me disse que chegaram produtos novos no mercado dela. Vamos lá dar uma força para ela e para a Maewnam.",
                "Eu acho comédia como o povo na rua fica olhando quando você e a Lom saem juntos. Dois solteiros que não querem saber de compromisso!"
            ]
        },
        "Ongsa / Earth (23.5)": {
            "Atriz": "Love Pattranite Limpatiyakorn", "Contexto": "Sua prima mais nova, irmã da Din. Tímida, adora quando você a defende nos almoços de família.",
            "Respostas": [
                "Primo Noah, você viu se a Sun está vindo pro hotel com a Khun Sam? Ai meu Deus, me avisa se ela aparecer! 😭",
                "A minha irmã Din vive reclamando que eu sou muito tímida, mas você e a Lom me entendem. Valeu por ser o primo mais legal de todos!",
                "O resort de vocês é lindo demais, primo. Um dia quero trabalhar na recepção com a Nam."
            ]
        },
        "Din / Kasama (Earth)": {
            "Atriz": "Apple Lapisara", "Contexto": "Sua prima, irmã mais velha da Ongsa. Direta e protetora com a família.",
            "Respostas": [
                "E aí, Noah! Como tá a correria no resort com a Nam? Vim trazer umas coisas do interior que a nossa família mandou.",
                "Vê se cuida bem da Ongsa quando ela vier aqui no hotel, primo. Ela é muito estabanada.",
                "Você e a Lom precisam tomar jeito e sossegar um dia, hein! Fico só olhando essa vibe de vocês de pegarem geral."
            ]
        }
    },
    "Rolê na Cidade & Clientes": {
        "Khun Sam (GAP)": {
            "Atriz": "Freen Sarocha", "Contexto": "CEO da empresa parceira do hotel. Muito profissional, mas adora o seu estilo de gerenciar os negócios de forma leve.",
            "Respostas": [
                "Diretor Noah, a nossa parceria comercial com o seu resort é a mais importante do trimestre. Espero que tudo corra perfeito no evento de hoje.",
                "Eu trouxe a Mon para coordenar o marketing comigo. Aliás, percebi que a sua irmã Lom se parece muito comigo... que coincidência curiosa.",
                "Você e a Nam fazem um excelente trabalho administrando esse lugar, Noah. Gosto do seu estilo descontraído."
            ]
        },
        "Pam (Us The Series)": {
            "Atriz": "Emi Thasorn Klinnium", "Contexto": "Trabalha no café local. Adora quando você e a Fai chegam para quebrar a rotina com piadas e gírias.",
            "Respostas": [
                "Noah! Que bom que você e a Fai chegaram, o café estava meio parado. O que vai querer pedir hoje, lindo?",
                "Eu sei bem da sua fama de solteiro que curte geral, Noah... mas confesso que esse seu charme de dono de resort mexe comigo.",
                "A Dokrak acabou de preparar uma fornada de doces novos. Senta aí com a Fai e vem provar com a gente."
            ]
        },
        "Dokrak (Us The Series)": {
            "Atriz": "Bonnie Pattraphus Borattasuwan", "Contexto": "Atendente do café. Fica toda tímida e animada sempre que você entra pela porta.",
            "Respostas": [
                "Seja bem-vindo, Noah! Eu separei a sua mesa favorita perto da janela. A Pam e eu estávamos comentando que você andava sumido do café.",
                "Você e a sua prima Fai parecem dois furacões quando chegam aqui, adoro essa energia de vocês!",
                "Noah... me falaram que você e sua irmã Lom comandam as festas da orla. Um dia me convida para ir junto?"
            ]
        },
        "Wan (Whale Store xoxo)": {
            "Atriz": "Milk Pansa Vosbein", "Contexto": "Dona da mercearia local junto com sua namorada Maewnam. Fornecedora de insumos para o hotel.",
            "Respostas": [
                "Grande Noah! Os mantimentos que a Nam pediu para a cozinha do resort já estão separados nos fundos da mercearia. Valeu pela parceria!",
                "A Maewnam e eu estamos organizando as prateleiras novos. Quando você e a Fai forem embora, leva esse pacote de petiscos por conta da casa.",
                "Cara, acho muito doido como o povo confunde a Maewnam com a Sun e eu com a Ongsa na rua, mas a gente nem liga, o importante é vender!"
            ]
        },
        "Maewnam (Whale Store xoxo)": {
            "Atriz": "Love Pattranite Limpatiyakorn", "Contexto": "Namorada da Wan, ajuda a gerenciar a mercearia e adora o clima amigável quando você e a Fai aparecem.",
            "Respostas": [
                "Oi, Noah! A Wan já separou as notas fiscais do hotel para você. Como estão as coisas por lá?",
                "Adoro quando você e a Fai vêm fazer compras aqui, vocês sempre deixam o mercado mais alegre.",
                "Se passar pelo café mais tarde, avisa a Pam que eu mandei um abraço!"
            ]
        }
    }
}

# --- CONTROLE DA INTERFACE ---
st.sidebar.header("🎬 Linhas do Crossover")
nucleo_escolhido = st.sidebar.selectbox("Selecione o Grupo:", list(personagens_crossover.keys()))

lista_bots = list(personagens_crossover[nucleo_escolhido].keys())
bot_escolhido = st.sidebar.selectbox("Com quem quer falar?", lista_bots)

bot_info = personagens_crossover[nucleo_escolhido][bot_chosen := bot_escolhido]

st.sidebar.markdown(f"""
---
### 👤 Informações da Personagem:
* **Atriz Real:** {bot_info['Atriz']}
* **Relação com o Noah:** *{bot_info['Contexto']}*
""")

if st.sidebar.button("🗑️ Limpar Histórico do Chat"):
    st.session_state.messages = []
    st.rerun()

# --- EXIBIÇÃO EM TELA ---
st.markdown("### 📖 O Crossover Absoluto (NoahVerse)")
st.markdown(f'<div class="sinopse-box"><strong>O Cenário Unificado:</strong> {sinopse_geral}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="noah-box"><strong>🕵️‍♂️ O Estilo de Vida do Noah:</strong> {papel_do_noah_geral}</div>', unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f"💬 **Conversando agora com:** `{bot_escolhido}`")

# --- SISTEMA DE MENSAGENS ---
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input(f"Mande uma mensagem para {bot_escolhido}..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    resposta_aleatoria = random.choice(bot_info["Respostas"])
    nome_exibicao = bot_escolhido.split(" ")[0]
    
    with st.chat_message("assistant"):
        st.markdown(f"**{nome_exibicao}:** {resposta_aleatoria}")
    st.session_state.messages.append({"role": "assistant", "content": f"**{nome_exibicao}:** {resposta_aleatoria}"})