# Mistérios do Índico — RPG de Análise Combinatória

Jogo 2D em Python/Pygame com temática moçambicana, cinco fases e desafios de Análise Combinatória.

## Requisitos

- Python 3.10 a 3.15
- pygame-ce 2.5.8 (compatível com Python 3.14 no Windows)

## Como executar

1. Descompacte a pasta do projeto.
2. Abra um terminal dentro da pasta `Misterios_do_Indico_RPG_Adventure`.
3. No PowerShell, execute `python -m pip uninstall -y pygame` para remover a versão antiga, se existir.
4. Instale as dependências: `python -m pip install --upgrade pip` e depois `python -m pip install -r requirements.txt`.
5. Execute: `python main.py`.

## Controlos

- `W`, `A`, `S`, `D` ou setas: movimentar o Amil.
- `E`: conversar com o Mestre Índico quando estiver próximo.
- `E`, `ENTER` ou `ESPAÇO`: avançar os diálogos.
- Clique numa das quatro alternativas: responder ao desafio.
- `H`: mostrar/ocultar uma pista.
- `I`: abrir/fechar o diário de viagem.
- `ESC`: pausa / voltar.
- `M`: ligar/desligar a música.
- `N`: ligar/desligar os efeitos sonoros.
- `R`: reiniciar depois da vitória ou derrota.

## Funcionalidades

- Exploração top-down em cinco cenários moçambicanos.
- Personagem Amil com folha de sprites 2D e animação de caminhada em quatro direcções.
- Colisão básica com limites do cenário e com o NPC.
- Conversas com o Mestre Índico, com introdução e curiosidade de cada destino.
- Cinco bancos de perguntas, com alternativas embaralhadas e sem repetição até esgotar o banco da fase.
- Explicação da resposta, pistas, progresso por fase, máximo de cinco erros e 12 acertos para concluir.
- Música em loop e efeitos sonoros independentes.

## Estrutura

- `main.py`: lógica e interface do jogo.
- `assets/`: cenários, personagens, folha de animação, música e efeitos.
- `requirements.txt`: dependências.

## Nota sobre os recursos

A folha `assets/amil_walk_sheet.png` contém 16 poses do Amil, organizadas em quatro direcções com quatro quadros por direcção. O código corta automaticamente os quadros e usa-os na animação.


## Novidades da versão 3
- Cada uma das cinco regiões tem agora uma personagem principal própria, com nome, função, apresentação e curiosidade contextual.
- Lina é a personagem do Mercado das Capulanas e a Dra. Amina acompanha a fase da Gorongosa; as restantes regiões têm personagens próprias.
- Os retratos recebem tonalidades diferentes por região para ajudar a distingui-los.
- O nome da personagem aparece na exploração, nos diálogos e no título do desafio.

Nota: foram preservados os recursos gráficos e sonoros da versão recebida. A alteração foi verificada quanto à sintaxe Python; a execução gráfica completa deve ser testada no computador onde o jogo será apresentado.


## Versão 4 — melhoria visual e narrativa
Consulta ALTERACOES_V4.md para conhecer os novos cenários, personagens, curiosidades rotativas e animação de vitória.


Versão 6: cenário artístico inspirado em Maputo, trilha instrumental original inspirada na marrabenta, progressão de dificuldade ajustada e retratos ampliados nos diálogos.
