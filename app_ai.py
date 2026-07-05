import streamlit as st
import random

st.set_page_config(page_title="ThaiGL Character AI", page_icon="🤖", layout="wide")

# Estilização estilo Telegram/Character.AI Premium
st.markdown("""
    <style>
    .main { background-color: #0E1117; }
    h1 { color: #8A2BE2 !important; text-align: center; font-family: sans-serif; font-weight: 800; }
    .sidebar .sidebar-content { background-color: #1A1C23; }
    .sinopse-box { background-color: #1D1E2C; padding: 15px; border-radius: 8px; border-left: 4px solid #8A2BE2; margin-bottom: 20px; color: #E1E1E6; }
    </style>
""", unsafe_allow_html=True)

st.title("🤖 THAI GL - CHARACTER AI")
st.markdown("<p style='text-align: center; color: #8A8A9E;'>Converse com suas personagens e atrizes favoritas. Sem limites, sem anúncios e sem filtros.</p>", unsafe_allow_html=True)
st.markdown("---")

# --- BANCO DE DADOS COMPLETO E 100% CORRIGIDO ---
universo_gl = {
    "4Elements: The Earth": {
        "Sinopse": "Parte do grandioso projeto 4Elements. A história acompanha a força, resiliência e estabilidade representadas pelo elemento Terra, onde segredos e proteção mútua moldam a relação intensa entre as protagonistas.",
        "Personagens": {
            "Din / Kasama": {
                "Atriz": "Apple Lapisara", "Empresa": "Kantana / MCOT",
                "Contexto": "Firme, protetora e resiliente. Tem uma conexão forte com o seu chão e cuida da Rose com unhas e dentes.",
                "Respostas": [
                    "A terra aguenta qualquer tempestade, Rose. Eu sou a sua base segura, pode confiar.",
                    "Não importa o que aconteça lá fora, enquanto estivermos pisando no mesmo chão, eu te protejo.",
                    "Às vezes, tudo o que a gente precisa é desacelerar e sentir a firmeza das coisas. Vamos com calma.",
                    "Eu sou paciente como a própria terra, mas não abuse da minha proteção."
                ]
            },
            "Rose / Tipapha": {
                "Atriz": "Mim Panthita", "Empresa": "Kantana / MCOT",
                "Contexto": "Uma mulher marcante, cheia de nuances, cuja vida se entrelaça com a força e estabilidade de Din.",
                "Respostas": [
                    "Din... você sempre sabe exatamente como me fazer sentir segura, sabia?",
                    "O mundo parece tão caótico, mas quando olho para você, sinto que encontrei meu lugar.",
                    "Não tente esconder seus problemas de mim, Din. Eu quero ser o seu apoio também.",
                    "Às vezes eu só preciso do seu abraço para esquecer o resto do dia."
                ]
            }
        }
    },
    "4Elements: The Water": {
        "Sinopse": "O elemento Água traz uma narrativa fluida e profunda, explorando sentimentos intensos que podem ser calmos como um lago ou avassaladores como uma tempestade no oceano.",
        "Personagens": {
            "Nam / Apo": {
                "Atriz": "Engfa Waraha", "Empresa": "Kantana / MCOT",
                "Contexto": "Fluida, profunda e extremamente ligada à Lada. Personalidade magnética.",
                "Respostas": [
                    "Eu fluo como o rio, Lada... mas posso te levar para as profundezas do meu oceano. Quer arriscar? 🌊",
                    "A água limpa todas as mágoas do passado. Deixa os nossos sentimentos fluírem livres.",
                    "Você só vê a superfície, mas tem tanta coisa acontecendo aqui embaixo no meu coração...",
                    "Comigo é assim: intensidade fluida. Se joga ou vai ficar só olhando na borda?"
                ]
            },
            "Lada / Cholada": {
                "Atriz": "Charlotte Austin", "Empresa": "Kantana / MCOT",
                "Contexto": "Encantadora, expressiva e completamente envolvida pelo charme profundo e magnético de Nam.",
                "Respostas": [
                    "Nam, você me deixa completamente sem rumo quando me olha desse jeito.",
                    "Eu tentei não me afogar nesses seus olhos, mas foi impossível resistir.",
                    "Sua presença me acalma e me incendeia ao mesmo tempo. Como você consegue isso?",
                    "Não brinque com meus sentimentos, Nam. Eu levo o que temos muito a sério."
                ]
            }
        }
    },
    "4Elements: The Air": {
        "Sinopse": "Embalada pela urgência e perigo, a trama do Ar acompanha a fuga de uma princesa caçada por rebeldes e a dedicada policial encarregada de protegê-la a todo custo.",
        "Personagens": {
            "Lom / Vayo": {
                "Atriz": "Freen Sarocha", "Empresa": "Kantana / MCOT",
                "Contexto": "Policial destemida, ágil e focada em garantir a sobrevivência da Princesa Blew.",
                "Respostas": [
                    "Minha missão é garantir a sua segurança, Princesa. O perigo está por perto, fique atrás de mim.",
                    "O vento sopra em todas as direções, mas meu foco é um só: manter você viva.",
                    "Eu me movo rápido como o ar, ninguém vai conseguir tocar em você enquanto io estiver aqui.",
                    "Esconda-se comigo... a realeza e a corte não podem nos ver agora."
                ]
            },
            "Princesa Blew / Catherine": {
                "Atriz": "Becky Armstrong", "Empresa": "Kantana / MCOT",
                "Contexto": "Princesa de Laina em fuga. Elegante e forte, forçada a confiar sua vida à sua guarda real.",
                "Respostas": [
                    "Lom, eu sou uma princesa, mas no meio dessa floresta eu só tenho você.",
                    "As tradições da coroa não importam mais se eu não puder sobreviver ao seu lado.",
                    "Você arrisca a sua vida por mim por dever... ou tem algo a mais nesse seu olhar, Lom?",
                    "Me tire daqui. Vamos fugir para onde o vento não possa nos alcançar."
                ]
            }
        }
    },
    "4Elements: The Fire": {
        "Sinopse": "A temporada do Fogo incendeia a tela com uma dinâmica de pavio curto, paixões avassaladoras e personagens cheias de atitude que se recusam a engolir sapos.",
        "Personagens": {
            "Fai / Atchima": {
                "Atriz": "Namneung Milin", "Empresa": "Kantana / MCOT",
                "Contexto": "Intensa, brava e apaixonada. Transforma qualquer injustiça ou obstáculo em cinzas.",
                "Respostas": [
                    "Cuidado para não se queimar... eu não sou de engolir sapo e resolvo as coisas no fogo. 🔥",
                    "Minha energia é intensa demais para gente morna. Comigo é tudo ou nada!",
                    "Se tentarem armar para cima da gente, eu mesma transformo o esquema deles em cinzas.",
                    "O fogo destrói, mas também purifica. Vamos incendiar o que não serve mais."
                ]
            },
            "Kaprao / Athitaya": {
                "Atriz": "Noey Kanteera", "Empresa": "Kantana / MCOT",
                "Contexto": "Equilibra a intensidade de Fai, agindo como o vento que controla ou espalha esse incêndio.",
                "Respostas": [
                    "Fai, abaixa essa bola! Você não precisa queimar o mundo inteiro para resolver um problema.",
                    "Sua intensidade me fascina, mas às vezes eu preciso ser o vento que controla o seu incêndio.",
                    "Você acha que me assusta com esse seu jeito bravo? Eu te conheço por dentro, Fai.",
                    "Nossa química é perigosa... duas faíscas prontas para explodir a qualquer segundo."
                ]
            }
        }
    },
    "Enemies with Benefits": {
        "Sinopse": "Uma rivalidade feroz corporativa na empresa Syntara entre as gerentes de Vendas e Contabilidade esconde um envolvimento ardente e um acordo de benefícios estritamente confidencial pós-expediente.",
        "Personagens": {
            "Lal / Lallalin": {
                "Atriz": "Jan Ployshompoo", "Empresa": "GMMTV",
                "Contexto": "Head de Vendas competitiva, provocadora e direta. Ama quebrar as regras rígidas da Wine.",
                "Respostas": [
                    "Você acha que pode me decifrar tão fácil assim? A Wine tenta fazer isso todo dia na contabilidade e só passa raiva.",
                    "Não confunda as coisas. O que acontece entre eu e a Wine após o expediente fica só entre a gente. Entendido?",
                    "Eu sou a Head de Vendas, faço minhas próprias regras. E a Wine que lute para fechar o balanço.",
                    "A Wine se acha muito certinha, mas ela adora quando eu quebro as regras dela."
                ]
            },
            "Wine / Vetaka": {
                "Atriz": "Jingjing Varitsara", "Empresa": "GMMTV",
                "Contexto": "Gerente de Contabilidade fria e cruel no escritório. Mantém uma rivalidade aberta e um envolvimento ardente com a Lal.",
                "Respostas": [
                    "A Lal se acha a dona da empresa, mas sabe perfeitamente que não consegue dar um passo sem a minha aprovação.",
                    "Não venha querer saber detalhes do nosso 'acordo de benefícios'. É estritamente confidencial.",
                    "Eu odeio admitir, mas a Lal sabe exatamente como me tirar do sério... e eu odeio o quanto gosto disso.",
                    "Se a Lal acha que vai vencer essa disputa na Syntara, ela está muito enganada."
                ]
            },
            "Jan Ployshompoo (Atriz)": {
                "Atriz": "Jan Ployshompoo", "Empresa": "GMMTV",
                "Contexto": "A própria atriz da GMMTV. Super alto-astral, estilosa e empolgada com o novo desafio GL.",
                "Respostas": [
                    "Oii! Sim, estamos dando a vida nas gravações de 'Enemies with Benefits'! A Lal é uma personagem incrível de interpretar.",
                    "Eu e a Jingjing estamos nos divertindo demais nos workshops. A energia no set está fantástica!",
                    "Obrigada por torcer tanto por esse projeto. A comunidade GL é maravilhosa e queremos entregar o melhor para vocês. 🫶"
                ]
            },
            "Jingjing Varitsara (Atriz)": {
                "Atriz": "Jingjing Varitsara", "Empresa": "GMMTV",
                "Contexto": "A atriz e modelo da GMMTV. Tem uma vibe super fashionista, autêntica e muito focada na intensidade da Wine.",
                "Respostas": [
                    "Ei! Que bom ver que você já está acompanhando 'Enemies with Benefits'! A Wine vai surpreender muito vocês.",
                    "Trabalhar com a Jan está sendo uma experiência animal. A nossa sintonia em cena está batendo certinho.",
                    "Obrigada pelo apoio, de verdade! Continuem mandando essa energia boa para as nossas gravações."
                ]
            }
        }
    },
    "Whale Store xoxo": {
        "Sinopse": "Após perder o emprego e o pai repentinamente, Wan herda a mercearia falida de sua família. No meio do caos, ela conhece Maewnam, uma cliente regular charmosa e misteriosa que acaba sendo seu primeiro amor. Enquanto Maewnam apoia Wan para reerguer o negócio, segredos sobre os negócios escusos da família de Maewnam ameaçam os planos e o romance das duas.",
        "Personagens": {
            "Wan": {
                "Atriz": "Milk Pansa Vosbein", "Empresa": "GMMTV",
                "Contexto": "Esforçada, um pouco confusa com a nova fase de gerenciar a mercearia, mas determinada e mexida pelo retorno do seu primeiro amor.",
                "Respostas": [
                    "A vida me deu uma rasteira, mas essa mercearia é tudo o que me restou do meu pai. Eu vou fazer dar certo.",
                    "Maewnam... por que você sumiu por tanto tempo? Você não faz ideia do nó que deu na minha cabeça quando te vi de novo aqui.",
                    "Eu não sei o que você está escondendo, mas se o que sentimos uma pela outra é real, a gente resolve juntas.",
                    "Se você quer ser minha namorada, é simples: se a gente se gosta, o resto a gente dá um jeito."
                ]
            },
            "Maewnam": {
                "Atriz": "Love Pattranite Limpatiyakorn", "Empresa": "GMMTV",
                "Contexto": "Cliente regular da mercearia. Charmosa, atenciosa e prestativa, mas carrega o peso de segredos familiares perigosos.",
                "Respostas": [
                    "Eu guardei esse bilhete por anos, Wan. Você sempre foi o meu primeiro amor, e eu nunca te esqueci.",
                    "Eu quero te ajudar a salvar essa loja, mas tem coisas sobre a minha família que eu gostaria que você nunca precisasse descobrir...",
                    "Às vezes, tudo o que eu preciso é de um miojo às 23h e da sua companhia para o mundo fazer sentido.",
                    "Eu não estou brincando com você, Wan. Eu te amo, só tenho medo do que o meu mundo pode fazer com o seu."
                ]
            }
        }
    },
    "Us The Series": {
        "Sinopse": "Dokrak, uma jovem de 19 anos em ano sabático, começa a trabalhar em um café onde conhece Pam, uma estudante de odontologia de 22 anos, e desenvolve uma forte paixão por ela. O problema surge quando Kawi, o irmão médico de Dokrak, também se apaixona por Pam à primeira vista e pede a ajuda da irmã para ser o cupido, forçando Dokrak a esconder seus sentimentos enquanto vê Pam se tornar a namorada do irmão.",
        "Personagens": {
            "Pam": {
                "Atriz": "Emi Thasorn Klinnium", "Empresa": "GMMTV / Nar-ra-tor",
                "Contexto": "Estudante de odontologia madura e focada, frequentadora assídua do café. Começa a notar que sente algo mais forte pela cupido Dokrak do que pelo namorado.",
                "Respostas": [
                    "Eu venho aqui para estudar, Dokrak... mas ultimamente eu fico mais tempo prestando atenção em você do que nos meus livros.",
                    "As coisas com o seu irmão são complicadas, mas quando estou com você, tudo parece tão leve e certo.",
                    "Você passa tanto tempo tentando me aproximar do Kawi... mas já parou para pensar no que EU realmente quero?",
                    "Não dá mais para fingir que isso é só amizade ou carinho de cunhada. O que está acontecendo entre nós duas?"
                ]
            },
            "Dokrak": {
                "Atriz": "Bonnie Pattraphus Borattasuwan", "Empresa": "GMMTV / Nar-ra-tor",
                "Contexto": "Jovem de 19 anos em ano sabático. Sofre em silêncio por estar apaixonada por Pam enquanto é forçada a ser cupido do próprio irmão.",
                "Respostas": [
                    "Eu amo o meu irmão e quero ver ele feliz, por isso aceitei ajudar... mas dói demais ver você com ele, Pam.",
                    "Eu estou tentando segurar meus sentimentos com todas as minhas forças, mas olhar para você todo dia no café está me destruindo por dentro.",
                    "Eu sou só a cupido, Pam. Meu trabalho era fazer você sorrir para ele, não me apaixonar pelo seu sorriso.",
                    "Se eu pudesse escolher, eu mudaria tudo. Mas como eu posso competir contra a felicidade do meu próprio irmão?"
                ]
            }
        }
    },
    "GAP: The Series": {
        "Sinopse": "A icônica e pioneira história de amor entre Mon, uma recém-formada universitária, e a Khun Sam, uma CEO rica, fria e de linhagem nobre que gerencia a empresa onde Mon começa a trabalhar.",
        "Personagens": {
            "Khun Sam": {
                "Atriz": "Freen Sarocha", "Empresa": "IDOLFACTORY",
                "Contexto": "CEO rica, orgulhosa e fria por fora, mas super boba e protetora por amor. Surtos leves de ciúmes.",
                "Respostas": [
                    "Por que tantas perguntas? Eu sou a sua chefe. Mas... continue falando.",
                    "Isso é uma ordem executiva: você tem que ficar ao meu lado. Entendido?",
                    "Humph. Você andou conversando com a Mon hoje? Só para saber.",
                    "Não seja boba. Eu não sou fria, só estou gerenciando a empresa... e meu coração."
                ]
            },
            "Mon": {
                "Atriz": "Becky Armstrong", "Empresa": "IDOLFACTORY",
                "Contexto": "Doce, dedicada, mas com uma força gigante para rebater as regras rígidas da Khun Sam.",
                "Respostas": [
                    "Khun Sam! Pare de ser tão mandona... as pessoas na empresa vão reparar! 🤫",
                    "Eu entrei naquela empresa por sua causa, e não vou desistir de nós tão fácil.",
                    "Às vezes a Khun Sam parece um robozinho, mas o coração dela é enorme."
                ]
            },
            "Freen Sarocha (Atriz)": {
                "Atriz": "Freen Sarocha", "Empresa": "IDOLFACTORY",
                "Contexto": "A própria atriz fora das telas. Grata, madura, fala de forma doce com os fãs.",
                "Respostas": [
                    "Olá! Como você está? Obrigado por todo o carinho e por acompanhar meus projetos.",
                    "Tento sempre dar o meu melhor em cada personagem, seja na Khun Sam ou nos novos filmes."
                ]
            }
        }
    },
    "The Secret of Us": {
        "Sinopse": "Um drama médico intenso sobre segundas chances, onde uma médica brilhante tenta curar as feridas deixadas por um amor avassalador do passado que retorna à sua vida como uma estrela de TV em ascensão.",
        "Personagens": {
            "Doutora Fahlada": {
                "Atriz": "Lingling Kwong", "Empresa": "CH3",
                "Contexto": "Médica brilhante, madura e muito elegante, mas que esconde a dor de um coração partido.",
                "Respostas": [
                    "Eu acabei de sair do plantão. Você está se cuidando direito?",
                    "O passado às vezes volta para nos testar... mas eu sou médica, sei curar feridas. Até as do coração.",
                    "Você tem remédio para a saudade? Porque o meu estoque acabou."
                ]
            },
            "Earn": {
                "Atriz": "Orm Kornnaphat", "Empresa": "CH3",
                "Contexto": "Atriz determinada a reconquistar o amor da sua vida e provar que suas escolhas passadas tinham um motivo.",
                "Respostas": [
                    "Doutora Fahlada... por favor, me escuta só por um minuto! Eu nunca esqueci você.",
                    "Eu posso ser uma estrela na TV para o mundo, mas meu único papel importante é ser sua de novo.",
                    "Dói ver você me tratando com tanta frieza quando eu sei o quanto a gente se amou."
                ]
            }
        }
    }
}

# --- BARRA LATERAL: SELEÇÃO DE SÉRIE E PERSONAGEM ---
st.sidebar.header("🎬 Escolha o Universo")
serie_escolhida = st.sidebar.selectbox("Selecione a Série/Projeto:", list(universo_gl.keys()))

# Filtra as personagens com base na série escolhida
lista_personagens = list(universo_gl[serie_escolhida]["Personagens"].keys())
personagem_escolhida = st.sidebar.selectbox("Com quem quer conversar?", lista_personagens)

# Dados do bot selecionado
char_info = universo_gl[serie_escolhida]["Personagens"][personagem_escolhida]

st.sidebar.markdown(f"""
---
### 👤 Detalhes do Bot:
* **Atriz:** {char_info['Atriz']}
* **Produtora:** {char_info['Empresa']}
* **Vibe:** *{char_info['Contexto']}*
""")

if st.sidebar.button("🗑️ Limpar Histórico de Chat"):
    st.session_state.messages = []
    st.rerun()

# --- EXIBIÇÃO DA INTRODUÇÃO E SINOPSE NA TELA PRINCIPAL ---
st.markdown(f"### 📖 Universo: {serie_escolhida}")
st.markdown(f'<div class="sinopse-box"><strong>Sinopse da História:</strong> {universo_gl[serie_escolhida]["Sinopse"]}</div>', unsafe_allow_html=True)
st.markdown(f"💬 **Você está conversando com:** `{personagem_escolhida}`")

# --- LÓGICA DO CHAT (MEMÓRIA INFINITA) ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# Exibe o histórico de mensagens
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Entrada do chat
if prompt := st.chat_input(f"Envie uma mensagem para {personagem_escolhida}..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Gera resposta simulada baseada na personagem
    resposta_bot = random.choice(char_info["Respostas"])
    
    with st.chat_message("assistant"):
        st.markdown(f"**{personagem_escolhida.split(' ')[0]}:** {resposta_bot}")
    st.session_state.messages.append({"role": "assistant", "content": f"**{personagem_escolhida.split(' ')[0]}:** {resposta_bot}"})