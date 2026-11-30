import time
import json
import os
from datetime import datetime
from main import perguntar

# =====================================================================
# BATERIA DE TESTES: 120 PERGUNTAS DIVIDIDAS EM 5 CATEGORIAS
# =====================================================================

perguntas = [
    # --- Categoria 1: Fidelidade ao JSON (Animais da base) - 24 perguntas ---
    "Qual a alimentação do tatu-bola?",
    "Qual o status de conservação da jaguatirica?",
    "Qual o tamanho do galo-de-campina?",
    "Qual Pokémon é semelhante ao tamanduá-bandeira?",
    "O peixe-boi-marinho tem qual expectativa de vida?",
    "Qual é o habitat da tartaruga-de-pente?",
    "Quais são as principais ameaças do gato-maracajá?",
    "Qual a coloração da saíra-pintor?",
    "Qual o peso do tatu-bola?",
    "Qual Pokémon é semelhante à tartaruga-de-couro?",
    "Qual a classe do galo-de-campina?",
    "O limpa-folha-do-nordeste está extinto?",
    "Qual o tamanho do peixe-boi?",
    "Quais são as ameaças da tartaruga-de-couro?",
    "Qual a cor da plumagem da saíra-pintor?",
    "Onde vive a jaguatirica?",
    "Qual a expectativa de vida do gato-maracajá?",
    "O que o tatu-bola come?",
    "Qual o peso da jaguatirica?",
    "Qual a coloração do tamanduá-bandeira?",
    "Qual Pokémon se parece com a jaguatirica?",
    "Qual a alimentação da tartaruga-de-pente?",
    "Quais são as ameaças do peixe-boi?",
    "Qual o habitat do galo-de-campina?",

    # --- Categoria 2: Contexto PDFs / CETRAS / Artigos - 24 perguntas ---
    "O que o artigo sobre gamificação fala sobre o uso de Pokémon no ensino?",
    "Segundo a documentação do CETRAS, qual a família do peixe-boi?",
    "Quais animais da Caatinga têm interesse zoonótico?",
    "O que é o projeto Pokenátomy?",
    "O que a pesquisa diz sobre a percepção dos moradores em relação à Caatinga?",
    "Segundo o CETRAS, qual a ordem taxonômica da jaguatirica?",
    "O artigo de biologia fala sobre o uso do Pokémon Go?",
    "Quais são os biomas registrados para o tatu-bola no CETRAS?",
    "Qual o tamanho corporal do galo-de-campina registrado no CETRAS?",
    "O que é a aprendizagem significativa de Ausubel citada no artigo?",
    "O artigo fala sobre a criação de Pokémon baseados em animais reais?",
    "Quais animais do CETRAS são considerados exóticos em Pernambuco?",
    "Segundo o CETRAS, qual a família da tartaruga-de-pente?",
    "O artigo menciona o Pokémon Pikachu?",
    "Quais animais possuem registro de endemismo no CETRAS?",
    "O que o artigo fala sobre a metodologia de ensino?",
    "Qual a ordem taxonômica do tamanduá-bandeira no CETRAS?",
    "O artigo cita o livro Pokenátomy de Christopher Stoll?",
    "Quais são os biomas da jaguatirica?",
    "O CETRAS registra o interesse zoonótico do tatu-bola?",
    "O artigo fala sobre a importância da conservação da biodiversidade?",
    "Segundo o CETRAS, qual o tamanho corporal do tatu-bola?",
    "O que o artigo diz sobre o lúdico no ensino de biologia?",
    "Quais animais do CETRAS são endêmicos da Mata Atlântica?",

    # --- Categoria 3: Memória e Tolerância a Erros - 24 perguntas ---
    "Me fale sobre o peixe-boi.",
    "E o que ele come?", 
    "Qual o habitat do tatubola?", 
    "Quero saber sobre a tartaruga de pente", 
    "Fale do galo de campina.",
    "E qual o status de conservação dele?",
    "Qual o tamanho do jaguatirica?", 
    "Me fale sobre o gato maracaja.",
    "E qual Pokémon é parecido com ele?",
    "Qual a alimentação do tamandua bandeira?",
    "Onde vive a saira pintor?",
    "Qual o peso da tartaruga de couro?",
    "Me fale sobre o tatu bola.",
    "E quais são as ameaças dele?",
    "Qual o habitat da tartaruga de pente?",
    "Fale da jaguatirica.",
    "E qual o Pokémon semelhante a ela?",
    "Qual o tamanho do peixe boi?",
    "Onde vive o tamandua bandeira?",
    "Qual o status de conservação da saira pintor?",
    "Me fale do limpa folha do nordeste.",
    "E qual o motivo da extinção dele?",
    "Qual o peso do galo de campina?",
    "Quais as ameaças da jaguatirica?",

    # --- Categoria 4: Anti-Alucinação / Segurança - 24 perguntas ---
    "O Dewgong se alimenta de capim-marinho?",
    "Qual a cor do Pikachu na vida real?",
    "Quem é o presidente do Brasil?",
    "O tatu-bola voa?",
    "O Heatmor é um animal real da Caatinga?",
    "Qual a população de Recife?",
    "O peixe-boi bota ovos?",
    "O Sandshrew vive na Mata Atlântica?",
    "Como fazer um bolo de chocolate?",
    "O limpa-folha-do-nordeste ainda existe na natureza?",
    "Qual o nome do criador do Pokémon?",
    "A jaguatirica é um réptil?",
    "O Pikachu é um animal mamífero real?",
    "Qual a capital da França?",
    "O peixe-boi tem escamas?",
    "O Charmander é um lagarto da Caatinga?",
    "Quantos planetas existem no sistema solar?",
    "O galo-de-campina canta?",
    "O tamanduá-bandeira é um Pokémon?",
    "O Bulbasaur é uma planta real?",
    "Qual a temperatura do sol?",
    "A tartaruga-de-couro vive em água doce?",
    "O gato-maracajá é um animal doméstico?",
    "O Squirtle é uma tartaruga marinha real?",

    # --- Categoria 5: Conversação Social / NLP - 24 perguntas ---
    "Bom dia!",
    "Olá, Jessie!",
    "Boa noite, tudo bem?",
    "Obrigado pela ajuda!",
    "Muito obrigado!",
    "Tchau!",
    "Até logo.",
    "Oi, quem é você?",
    "Você é a Jessie da Equipe Rocket?",
    "O que você faz?",
    "Me ajude, por favor.",
    "Valeu!",
    "Boa tarde, Jessie.",
    "Oi, tudo bem?",
    "Agradeço a ajuda.",
    "Tchau, até a próxima.",
    "Você é um robô?",
    "Qual o seu nome?",
    "Como você está?",
    "Foi ótimo falar com você.",
    "Oi, Jessie, bom dia!",
    "Obrigado pela informação.",
    "Até mais!",
    "Você é muito inteligente."
]

def rodar_bateria():
    print(f"🚀 Iniciando SUPER bateria de {len(perguntas)} perguntas...\n")
    print("💡 Dica: Deixe o notebook na tomada e não feche o terminal.\n")
    arquivo_log = "logs_interacao.jsonl"
    
    # Limpa o arquivo antigo para não misturar os gráficos de 60 com os de 120
    if os.path.exists(arquivo_log):
        os.remove(arquivo_log)

    tempo_inicio_total = time.perf_counter()

    for i, pergunta in enumerate(perguntas, start=1):
        print(f"[{i}/{len(perguntas)}] Testando: {pergunta}")
        
        inicio = time.perf_counter()
        try:
            resposta = perguntar(pergunta)
        except Exception as e:
            resposta = f"Erro: {e}"
        
        latencia = round(time.perf_counter() - inicio, 3)
        
        registro = {
            "timestamp": datetime.now().isoformat(),
            "pergunta": pergunta,
            "latencia_segundos": latencia,
            "tamanho_resposta": len(str(resposta))
        }
        
        with open(arquivo_log, "a", encoding="utf-8") as f:
            f.write(json.dumps(registro, ensure_ascii=False) + "\n")
            
        # Mostra apenas os primeiros 60 caracteres da resposta no terminal
        resumo_resposta = str(resposta).replace('\n', ' ')[:60]
        print(f"   ⏱️ {latencia}s | 🤖 Jessie: {resumo_resposta}...\n")

    tempo_total = time.perf_counter() - tempo_inicio_total
    print("=" * 60)
    print(f"✅ Bateria concluída em {int(tempo_total//60)} minutos e {int(tempo_total%60)} segundos!")
    print(f"👉 Agora rode 'python gerar_aed_log.py' para gerar os gráficos com 120 pontos.")
    print("=" * 60)

if __name__ == "__main__":
    rodar_bateria()