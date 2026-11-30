# Versão 9 — ajuste de colisões e posicionamento

## Alterações
- Reestruturadas as áreas transitáveis de cada uma das cinco regiões.
- As áreas de caminhada foram restringidas a corredores pavimentados/visíveis nos fundos, para evitar que o Amil atravesse água, telhados, bancas e monumentos.
- Reposicionados os NPCs e os pontos iniciais do Amil dentro das áreas transitáveis.
- Mantidos obstáculos locais em cada corredor.
- Reduzido o passo máximo por actualização para diminuir a possibilidade de atravessar obstáculos entre frames.
- A colisão continua a considerar a zona dos pés do personagem.

## Verificações realizadas
- Sintaxe do `main.py` validada com `py_compile`.
- Os cinco pontos iniciais e as cinco posições dos NPCs foram verificados contra as áreas transitáveis e os obstáculos definidos.
- O ambiente de preparação não dispõe de Pygame, pelo que não foi possível executar o jogo graficamente. É necessário confirmar os percursos em Windows e ajustar coordenadas caso o cenário apresente diferenças visuais.
