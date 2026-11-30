# Alterações da versão 8 — posicionamento e colisões

- Reposicionadas as cinco personagens NPC em zonas pavimentadas e transitáveis dos respectivos cenários.
- Reposicionados os pontos iniciais do Amil para que cada fase comece numa zona acessível e próxima do percurso.
- Definidos limites de caminhada específicos para cada cenário, evitando água, telhados, bancas, jardins e zonas fora do passeio.
- Substituídos os obstáculos genéricos por obstáculos específicos de cada fundo.
- A colisão passou a considerar a zona dos pés do Amil, em vez do rectângulo de todo o sprite.
- A distância de interacção com NPC foi tornada mais previsível.
- Mantidos os diálogos, perguntas, curiosidades, música e restantes funcionalidades da versão 7.

## Verificação
- Sintaxe Python validada com `py_compile`.
- Verificados os cinco pontos de início e as cinco posições de NPC face aos limites e obstáculos configurados.
- O ambiente de preparação não tem Pygame instalado; por isso, não foi possível efectuar um teste gráfico completo. Os limites e obstáculos devem ser confirmados em execução no Windows.
