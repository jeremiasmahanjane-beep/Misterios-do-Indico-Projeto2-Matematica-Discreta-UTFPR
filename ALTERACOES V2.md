# Alterações da versão 2

1. Corrigido o sistema de alternativas: a resposta correcta agora é incluída entre as quatro opções, juntamente com três distratores, e a ordem é aleatória.
2. Adicionada a folha de sprites 2D do Amil, com 16 poses e animação de caminhada para baixo, esquerda, direita e cima.
3. Melhorado o movimento top-down com WASD e setas, velocidade independente da taxa de quadros e movimento diagonal normalizado.
4. Adicionadas colisões básicas com os limites do cenário e com o Mestre Índico.
5. Adicionado um sistema de diálogo em três momentos: introdução da fase, curiosidade sobre o destino e fala do Amil antes do quiz.
6. O diálogo é iniciado ao aproximar-se do Mestre Índico e pressionar E; pode avançar com E, ENTER ou ESPAÇO.
7. Reforçada a continuidade da música de fundo, mantendo a trilha em loop e os efeitos sonoros em canais separados.
8. Actualizadas as instruções e o README com os controlos.

## Verificação realizada

- `main.py` passou pela verificação de sintaxe (`py_compile`).
- Os recursos de imagem e áudio foram mantidos e a nova folha de sprites foi adicionada à pasta `assets`.
- A execução gráfica interactiva não pôde ser testada neste ambiente porque o Pygame não está instalado e não foi possível descarregar dependências. Executar localmente com `pip install -r requirements.txt`.
