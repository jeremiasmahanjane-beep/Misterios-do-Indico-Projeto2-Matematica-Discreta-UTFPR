import pygame, sys, random, math
from pathlib import Path

pygame.init()
try: pygame.mixer.init()
except: pass
ROOT=Path(__file__).resolve().parent
A=ROOT/"assets"
SW,SH=1280,720
screen=pygame.display.set_mode((SW,SH),pygame.RESIZABLE)
pygame.display.set_caption("Mistérios do Índico — RPG de Análise Combinatória")
clock=pygame.time.Clock()
pygame.font.init()
F_TITLE=pygame.font.SysFont("georgia",34,bold=True)
F_HEAD=pygame.font.SysFont("georgia",23,bold=True)
F_TEXT=pygame.font.SysFont("arial",20)
F_SMALL=pygame.font.SysFont("arial",15)
F_BIG=pygame.font.SysFont("georgia",27,bold=True)
CREAM=(250,239,215); GOLD=(226,177,96); DARK=(32,28,27); PANEL=(38,32,30); WHITE=(255,255,245)
GREEN=(57,126,83); RED=(160,65,58)

PHASES=[
 {"name":"Praia do Costa do Sol","topic":"Princípio Fundamental da Contagem","need":1,"bg":"costa.png",
  "npc_name":"Dona Salima", "npc_role":"Guardiã da Ilha", "npc_sprite":"npc_salima.png", "npc_tint":(255,224,180),
  "intro":"Olá, viajante! Sou Dona Salima. Estamos na Praia do Costa do Sol, uma das zonas costeiras mais conhecidas de Maputo. Vamos explorar e contar possibilidades!",
  "fact":"A Baía de Maputo acompanha a vida da cidade e liga praias, pesca, transporte e comércio. Cada escolha no passeio pode ser contada pelo Princípio Fundamental da Contagem."},
 {"name":"Mercado Grossista","topic":"Permutação simples","need":2,"bg":"grossista.png",
  "npc_name":"Lina", "npc_role":"Artesã do Mercado", "npc_sprite":"npc_lina.png", "npc_tint":(255,255,255),
  "intro":"Bem-vindo ao Mercado Grossista! Sou Lina. Aqui circulam produtos de várias províncias. Vamos organizar bancas e mercadorias: a ordem pode mudar tudo.",
  "fact":"Os mercados grossistas abastecem vendedores e famílias. Organizar produtos em bancas diferentes é uma boa situação para estudar permutações."},
 {"name":"Catembe","topic":"Permutação com repetição e arranjo","need":2,"bg":"catembe.png",
  "npc_name":"Capitão Nuro", "npc_role":"Navegador do Índico", "npc_sprite":"npc_nuro.png", "npc_tint":(190,220,255),
  "intro":"Olá! Sou o capitão Nuro. Estamos em Catembe, diante da baía. Ajuda-me a organizar as partidas, os sinais e as rotas do transporte marítimo.",
  "fact":"Catembe está ligada à cidade de Maputo pela travessia da baía. Horários, embarcações e lugares podem ser organizados com técnicas de contagem."},
 {"name":"Praça dos Combatentes e Xipamanine","topic":"Combinação e arranjo","need":3,"bg":"pamanine.png",
  "npc_name":"Dra. Amina", "npc_role":"Bióloga da Gorongosa", "npc_sprite":"npc_amina.png", "npc_tint":(205,255,205),
  "intro":"Sou a Dra. Amina. Nesta zona movimentada de Maputo, entre comércio e transportes, precisamos de organizar equipas e distribuir funções com cuidado.",
  "fact":"As zonas comerciais de Maputo, como Xipamanine, são pontos de encontro de vendedores, clientes e transportadores. Formar equipas exige distinguir combinação de arranjo."},
 {"name":"Praça dos Heróis Moçambicanos","topic":"Problemas integrados e restrições","need":4,"bg":"herois.png",
  "npc_name":"Celso", "npc_role":"Arquivista da Cidade", "npc_sprite":"npc_celso.png", "npc_tint":(255,205,205),
  "intro":"Chegaste à Praça dos Heróis Moçambicanos! Sou Celso, guardião do arquivo da cidade. O último conjunto de enigmas reúne várias regras. Lê cada condição com atenção.",
  "fact":"A Praça dos Heróis Moçambicanos é um memorial nacional. A poucos quilómetros, o Aeroporto de Maputo recebe viajantes que chegam à capital. Neste desafio final, vais combinar diferentes técnicas de contagem."}
]
# Curiosidades rotativas: duas por conversa, sem repetir até percorrer a lista de cada região.
CURIOSITIES = [
 [
  "A Praia do Costa do Sol fica junto à Baía de Maputo e é conhecida pela sua frente marítima e restauração.",
  "A Baía de Maputo é um espaço importante para a pesca, o transporte marítimo e a actividade económica da região.",
  "Moçambique tornou-se independente a 25 de Junho de 1975.",
  "A luta de libertação nacional começou em 1964, segundo a cronologia histórica oficial.",
  "A 7 de Setembro de 1974 foi assinado o Acordo de Lusaka, que preparou a independência.",
  "A capital passou a chamar-se Maputo em 1976, depois da independência."
 ],
 [
  "O Mercado Grossista do Zimpeto é um importante ponto de abastecimento e circulação de produtos em Maputo.",
  "Os mercados urbanos aproximam produtores, transportadores, vendedores e consumidores de diferentes zonas do país.",
  "A FRELIMO foi fundada em 1962, em Dar-es-Salaam, com Eduardo Mondlane como primeiro presidente.",
  "A luta armada de libertação nacional começou em 1964.",
  "O Acordo de Lusaka foi assinado a 7 de Setembro de 1974, na Zâmbia.",
  "A independência foi proclamada à meia-noite de 25 de Junho de 1975."
 ],
 [
  "Catembe situa-se do outro lado da Baía de Maputo e está ligada à cidade por travessias e pela ponte Maputo–Katembe.",
  "A baía foi historicamente importante para a navegação, a pesca e as ligações comerciais da região.",
  "A 25 de Junho de 1975, Samora Moisés Machel proclamou a independência de Moçambique.",
  "A cidade de Lourenço Marques passou a chamar-se Maputo em 1976.",
  "A Estação Ferroviária de Maputo foi inaugurada a 19 de Março de 1910.",
  "A construção da actual Estação Ferroviária de Maputo ficou concluída em 1916."
 ],
 [
  "Xipamanine é uma zona comercial e de transportes muito conhecida na cidade de Maputo.",
  "A Praça dos Combatentes, conhecida também como Praça da Junta, é um ponto importante de circulação e transportes em Maputo.",
  "A FRELIMO foi fundada em 1962 e a luta armada começou em 1964.",
  "O dia 25 de Junho assinala a Independência Nacional de Moçambique.",
  "O dia 3 de Fevereiro é assinalado como Dia dos Heróis Moçambicanos.",
  "O dia 7 de Abril é celebrado em Moçambique como Dia da Mulher Moçambicana."
 ],
 [
  "A Praça dos Heróis Moçambicanos foi inaugurada a 3 de Fevereiro de 1977.",
  "A Praça dos Heróis começou a ser construída em Novembro de 1976.",
  "A Estação Ferroviária de Maputo foi inaugurada em 19 de Março de 1910.",
  "O Aeroporto Internacional de Maputo é a principal porta aérea de entrada da capital.",
  "A capital passou oficialmente a designar-se Maputo em 1976.",
  "A independência de Moçambique foi proclamada em 25 de Junho de 1975."
 ]
]

# questions are written as clear quiz data; each answer includes an explanation and hint.
def q(s,a,opts,why,hint): return {"s":s,"a":str(a),"opts":[str(x) for x in opts],"why":why,"hint":hint}
BANK=[
[
q("Há 3 trilhos até ao farol e 2 meios de transporte. Escolhes um de cada. Quantas possibilidades?",6,[5,8,9],"3 × 2 = 6. Pelo Princípio Fundamental da Contagem, multiplicamos escolhas independentes.","Duas etapas independentes: multiplica."),
q("Um guia oferece 4 horários e 3 passeios. Quantos programas diferentes?",12,[7,9,16],"4 × 3 = 12 programas.","Multiplica o número de opções de cada etapa."),
q("Uma senha tem 2 letras; há 5 letras possíveis e pode repetir. Quantas senhas?",25,[10,20,15],"5 × 5 = 25 senhas.","A repetição mantém as cinco opções em cada posição."),
q("Um turista escolhe 1 de 3 museus e 1 de 4 restaurantes. Quantos roteiros?",12,[7,9,24],"3 × 4 = 12 roteiros.","Um museu e um restaurante."),
q("Uma bandeira tem 3 faixas; cada faixa pode ter 2 cores, com repetição. Quantas bandeiras?",8,[6,9,12],"2 × 2 × 2 = 2³ = 8.","Três posições com duas opções cada."),
q("Há 2 caminhos até ao forte e 5 do forte ao museu. Quantos percursos via forte?",10,[7,8,12],"2 × 5 = 10 percursos.","O caminho tem duas etapas."),
q("Uma loja tem 4 modelos e 3 cores de capulana. Quantas combinações modelo-cor?",12,[7,24,9],"4 × 3 = 12.","Escolhe um modelo e uma cor."),
q("Um código tem 3 algarismos, 4 opções por posição e repetição. Quantos códigos?",64,[12,24,16],"4³ = 4 × 4 × 4 = 64.","Quatro opções em cada uma das três posições."),
q("Há 3 barcos, 2 guias e 2 horários. Quantos passeios?",12,[7,9,16],"3 × 2 × 2 = 12.","Multiplica as três escolhas."),
q("Uma refeição permite 2 entradas, 3 pratos e 2 bebidas. Quantos menus?",12,[7,10,18],"2 × 3 × 2 = 12 menus.","Entrada × prato × bebida.")
],
[
q("Quatro tecidos diferentes serão colocados em fila. De quantas formas?",24,[12,16,20],"4! = 4 × 3 × 2 × 1 = 24.","Todos diferentes e a ordem importa."),
q("Cinco dançarinos alinham. Quantas filas?",120,[25,60,100],"5! = 120.","Permutação simples."),
q("Três símbolos diferentes numa sequência. Quantas sequências?",6,[3,9,12],"3! = 6.","Ordena os três elementos."),
q("Seis fotografias diferentes em linha. Quantas ordens?",720,[120,360,600],"6! = 720.","Seis elementos distintos."),
q("Quatro amigos em quatro cadeiras em linha. Quantas distribuições?",24,[16,12,20],"4! = 24.","A ordem das pessoas muda a disposição."),
q("Quantos anagramas tem MAR?",6,[3,9,12],"3! = 6, pois as três letras são diferentes.","Anagrama é uma ordenação."),
q("Cinco quadros diferentes lado a lado. Quantas ordens?",120,[60,25,100],"5! = 120.","Permutação de cinco elementos."),
q("Sete bandeiras distintas em fila. Quantas ordens?",5040,[720,2520,40320],"7! = 5040.","Calcula sete factorial."),
q("Quatro livros distintos numa estante. Quantas formas?",24,[12,8,16],"4! = 24.","A ordem importa."),
q("Seis atletas em linha para fotografia. Quantas posições?",720,[120,360,60],"6! = 720.","Permutação simples.")
],
[
q("Quantos anagramas distintos tem ANA?",3,[6,4,2],"3!/2! = 3, porque A aparece duas vezes.","Divide pelo factorial das repetições."),
q("Quantos anagramas distintos tem CASA?",12,[24,8,6],"4!/2! = 12.","A aparece duas vezes."),
q("Entre 5 pessoas, escolhem-se presidente e vice. Quantas escolhas ordenadas?",20,[10,25,15],"5 × 4 = 20. Os cargos são diferentes.","A ordem importa por causa dos cargos."),
q("Com 5 letras, quantos códigos de 3 letras diferentes?",60,[15,30,125],"5 × 4 × 3 = 60.","Sem repetição e com ordem: arranjo."),
q("Quantos anagramas distintos tem OVO?",3,[6,2,4],"3!/2! = 3.","O aparece duas vezes."),
q("Seis atletas disputam ouro e prata. Quantos resultados?",30,[15,36,12],"6 × 5 = 30.","Ouro e prata são posições diferentes."),
q("Com 4 letras, quantas sequências de 2 letras distintas?",12,[8,16,6],"4 × 3 = 12.","Quatro opções e depois três."),
q("Quantos anagramas distintos tem ARARA?",10,[20,30,60],"5!/(3! × 2!) = 10.","A repete três vezes e R duas."),
q("Entre 5 finalistas, quantos pódios de 1.º, 2.º e 3.º?",60,[10,15,125],"5 × 4 × 3 = 60.","A ordem dos lugares importa."),
q("Quantos anagramas distintos tem MAMA?",6,[12,24,4],"4!/(2! × 2!) = 6.","M e A aparecem duas vezes cada.")
],
[
q("Uma equipa de 3 é escolhida entre 6, sem cargos. Quantas equipas?",20,[120,18,36],"C(6,3) = 20.","Grupo sem cargos: combinação."),
q("Comissão de 2 pessoas entre 5. Quantas comissões?",10,[20,25,5],"C(5,2) = 10.","A ordem não importa."),
q("Grupos de 4 pessoas entre 7. Quantos?",35,[210,28,49],"C(7,4) = 35.","Combinação simples."),
q("Duplas entre 8 jogadores. Quantas?",28,[56,16,64],"C(8,2) = 28.","Inverter a dupla não cria outra dupla."),
q("Escolher 2 livros entre 6, sem ordem. Quantas escolhas?",15,[30,12,36],"C(6,2) = 15.","É uma combinação."),
q("Atribuir coordenador e secretário entre 5 candidatos. Quantas formas?",20,[10,25,15],"5 × 4 = 20.","Os cargos são diferentes: arranjo."),
q("Equipa de 3 escolhida entre 9 pessoas. Quantas equipas?",84,[504,72,27],"C(9,3) = 84.","Escolher um grupo: combinação."),
q("Pares de um conjunto de 7 elementos. Quantos?",21,[42,14,49],"C(7,2) = 21.","A ordem não importa."),
q("Escolher 4 questões entre 6. Quantas escolhas?",15,[360,24,12],"C(6,4) = 15.","Escolha sem ordem."),
q("Atribuir primeiro e segundo lugar entre 7 finalistas. Quantas formas?",42,[21,49,14],"7 × 6 = 42.","Os lugares são diferentes.")
],
[
q("Comissão de 3 entre 6, com Ana obrigatoriamente incluída. Quantas?",10,[20,15,60],"Ana fica fixa; escolhem-se 2 entre as outras 5: C(5,2)=10.","Fixa a pessoa obrigatória."),
q("Números de 3 algarismos distintos com 1,2,3,4,5; primeiro não pode ser 1. Quantos?",48,[60,36,64],"4 × 4 × 3 = 48.","Começa pela posição com restrição."),
q("Equipa de 4 entre 7, incluindo João. Quantas?",20,[35,15,120],"João fica fixo; C(6,3)=20.","Escolhe os restantes lugares."),
q("Anagramas distintos de BANANA. Quantos?",60,[120,30,360],"6!/(3! × 2!) = 60.","A repete três vezes e N duas."),
q("Ouro, prata e bronze entre 8 atletas. Quantas atribuições?",336,[56,512,168],"8 × 7 × 6 = 336.","A ordem das medalhas importa."),
q("Senha de 4 algarismos distintos de 0 a 5; primeiro não pode ser zero. Quantas?",300,[360,240,625],"5 × 5 × 4 × 3 = 300.","O primeiro algarismo tem cinco opções."),
q("Grupo com 2 rapazes de 5 e 2 raparigas de 4. Quantos grupos?",60,[90,36,120],"C(5,2) × C(4,2) = 10 × 6 = 60.","Combina cada grupo e multiplica."),
q("Seis pessoas em fila; duas específicas ficam juntas. Quantas filas?",240,[120,720,60],"Trata o par como bloco: 5! × 2! = 240.","Agrupa as duas pessoas num bloco."),
q("Comissão de 3 entre 8; duas pessoas específicas não podem estar juntas. Quantas?",50,[48,42,52],"C(8,3) − C(6,1) = 56 − 6 = 50.","Total menos casos proibidos."),
q("Código de 3 letras distintas entre 6; primeira letra fixa M. Quantos?",20,[120,30,15],"5 × 4 = 20.","A primeira posição já está ocupada.")
]
]

def wrap(text,font,maxw):
    words=text.split(); lines=[]; line=""
    for word in words:
        test=(line+" "+word).strip()
        if font.size(test)[0]<=maxw: line=test
        else:
            if line: lines.append(line)
            line=word
    if line: lines.append(line)
    return lines

def draw_text(s,text,pos,font,color,maxw=None,center=False,leading=5):
    x,y=pos
    lines=wrap(text,font,maxw) if maxw else [text]
    for line in lines:
        surf=font.render(line,True,color)
        rect=surf.get_rect()
        rect.midtop=(x,y) if center else (x,y)
        if not center: rect.topleft=(x,y)
        s.blit(surf,rect); y+=font.get_linesize()+leading
    return y

def panel(s,rect,fill=(34,27,25),edge=GOLD,r=14):
    rect = pygame.Rect(rect)
    pygame.draw.rect(s,fill,rect,border_radius=r)
    pygame.draw.rect(s,edge,rect,3,border_radius=r)
    pygame.draw.rect(s,(105,76,51),rect.inflate(-10,-10),1,border_radius=max(4,r-4))

def load_img(name,size=None):
    im=pygame.image.load(A/name).convert_alpha()
    if size: im=pygame.transform.smoothscale(im,size)
    return im

backgrounds={}
BG_FILES=["bg_costa_sol.png","bg_mercado_grossista.png","bg_catembe.png","bg_pamanine.png","bg_praca_herois.png"]
for p,bg_file in zip(PHASES,BG_FILES):
    try: backgrounds[p["bg"]]=load_img(bg_file,(SW,SH))
    except: backgrounds[p["bg"]]=None
try: backgrounds["airport"]=load_img("bg_aeroporto_maputo.png",(SW,SH))
except: backgrounds["airport"]=None
sprites={}
for n in ["amil_sprite.png","lina_sprite.png","guia_sprite.png"]:
    try: sprites[n]=load_img(n,(76,102))
    except: pass
npc_portraits={}
for p in PHASES:
    try:
        npc_portraits[p["npc_name"]]=load_img(p["npc_sprite"],(112,148))
    except: pass

# Folha de sprites 4x4 do Amil: quatro direcções e quatro poses por direcção.
player_frames={}
try:
    sheet=pygame.image.load(str(A/"amil_walk_sheet_v5.png")).convert_alpha()
    cell_w=sheet.get_width()//4; cell_h=sheet.get_height()//4
    direction_rows={"down":0,"left":1,"right":2,"up":3}
    for direction,row in direction_rows.items():
        player_frames[direction]=[]
        for col in range(4):
            frame=sheet.subsurface((col*cell_w,row*cell_h,cell_w,cell_h)).copy()
            bounds=frame.get_bounding_rect()
            if bounds.width and bounds.height:
                frame=frame.subsurface(bounds)
            player_frames[direction].append(pygame.transform.scale(frame,(76,104)))
except Exception as exc:
    print("Aviso: folha de animação do Amil não carregada:",exc)

# Original soundtrack and effects
music_on=True; sound_on=True
try:
    pygame.mixer.music.load(str(A/"marrabenta_indico.wav"))
    pygame.mixer.music.set_volume(.30)
    pygame.mixer.music.play(-1)
except: music_on=False
def sfx(name):
    if not sound_on: return
    try:
        snd=pygame.mixer.Sound(str(A/name)); snd.set_volume(.55); snd.play()
    except: pass

state="menu"; phase=0; phase_ok=0; total=0; errors=0; used=[set() for _ in range(5)]; curiosity_cursor=[0,0,0,0,0]; particles=[]
player=pygame.Rect(270,470,34,42); speed=250.0
facing="down"; walk_frame=0; walk_clock=0.0; moving=False
npc=pygame.Rect(600,440,50,62); interact=False; quiz=None; feedback=None; show_hint=False
dialogue_lines=[]; dialogue_index=0; dialogue_mode="intro"
start_ticks=pygame.time.get_ticks(); elapsed=0
particles=[]
curiosity_cursor=[0,0,0,0,0]
greeted=[False]*5
active_facts=[]
celebration_start=0

def reset():
    global phase,phase_ok,total,errors,used,player,state,start_ticks,facing,walk_frame,walk_clock,curiosity_cursor,particles,greeted,active_facts
    phase=0; phase_ok=0; total=0; errors=0; used=[set() for _ in range(5)]; curiosity_cursor=[0,0,0,0,0]; greeted=[False]*5; active_facts=[]; particles=[]
    player.update(*SPAWN_POINTS[0],34,42); facing="down"; walk_frame=0; walk_clock=0.0
    state="world"; start_ticks=pygame.time.get_ticks(); update_npc_position()

# Posições escolhidas sobre os passeios/áreas pavimentadas de cada cenário.
# O rectângulo NPC é a zona física junto aos pés, não o tamanho do retrato.
NPC_POINTS = [(760,510),(650,500),(820,530),(735,500),(650,500)]
SPAWN_POINTS = [(420,450),(450,445),(420,490),(545,450),(540,445)]

def update_npc_position():
    npc.size=(46,24)
    npc.center=NPC_POINTS[phase]

def new_question():
    global quiz,state,show_hint
    choices=[i for i in range(10) if i not in used[phase]]
    if not choices:
        used[phase].clear(); choices=list(range(10))
    idx=random.choice(choices); used[phase].add(idx)
    quiz=BANK[phase][idx].copy()
    quiz["context"]=active_facts[-1] if active_facts else PHASES[phase]["fact"]
    # A resposta correcta também precisa de fazer parte das quatro alternativas.
    opts=quiz["opts"][:3]+[quiz["a"]]
    random.shuffle(opts); quiz["opts"]=opts
    state="quiz"; show_hint=False


# Corredores transitáveis por cenário (coordenadas 1280x720).
# A zona jogável foi restringida às áreas de passeio/chão visíveis em cada fundo.
# Isto evita que o personagem suba para telhados, água, bancas ou monumentos.
WALK_BOUNDS = [
    pygame.Rect(145,420,990,165),  # Costa do Sol: passeio da marginal
    pygame.Rect(365,355,550,230),  # Grossista: corredor central entre bancas
    pygame.Rect(105,475,1070,110), # Catembe: passeio inferior do cais
    pygame.Rect(245,405,790,180),  # Xipamanine/Combatentes: faixa pedonal
    pygame.Rect(350,395,580,190),  # Praça dos Heróis: alameda pavimentada
]
# Obstáculos físicos adicionais que ficam dentro dos corredores permitidos.
SOLIDS = [
    [pygame.Rect(235,455,72,38), pygame.Rect(1000,450,70,42)],
    [pygame.Rect(390,500,75,45), pygame.Rect(815,500,75,45)],
    [pygame.Rect(175,520,80,35), pygame.Rect(1030,520,80,35)],
    [pygame.Rect(280,510,70,38), pygame.Rect(950,510,65,38)],
    [pygame.Rect(385,520,60,35), pygame.Rect(835,520,60,35)]
]

def foot_hitbox(rect):
    # Apenas a zona inferior do sprite representa os pés no chão.
    return pygame.Rect(rect.x+5, rect.bottom-17, rect.width-10, 15)

def blocked(rect):
    feet=foot_hitbox(rect)
    if not WALK_BOUNDS[phase].contains(feet):
        return True
    return any(feet.colliderect(obstacle) for obstacle in SOLIDS[phase])

def near_npc():
    # Interação curta e previsível, medida entre os pés do jogador e o NPC.
    dx=player.centerx-npc.centerx
    dy=player.bottom-npc.bottom
    return dx*dx+dy*dy <= 105*105

def begin_dialogue():
    global dialogue_lines,dialogue_index,state,active_facts,dialogue_mode
    p=PHASES[phase]
    dialogue_lines=[]
    dialogue_mode="intro"
    if not greeted[phase]:
        dialogue_lines.append((p["npc_name"],p["intro"]))
        greeted[phase]=True
    else:
        dialogue_lines.append((p["npc_name"],random.choice([
            "Continuemos a nossa descoberta. Tenho mais uma história desta região para partilhar contigo.",
            "Ainda há muito para conhecer por aqui. Repara nesta próxima curiosidade.",
            "A tua viagem continua! Descobri outro detalhe interessante que vai ajudar no desafio."
        ])))
    facts=CURIOSITIES[phase]
    cursor=curiosity_cursor[phase]
    active_facts=[]
    for _ in range(1):
        active_facts.append(facts[cursor])
        dialogue_lines.append((p["npc_name"],facts[cursor]))
        cursor=(cursor+1)%len(facts)
    curiosity_cursor[phase]=cursor
    dialogue_lines.append((p["npc_name"],f"Agora vamos transformar esta descoberta num desafio de {p['topic'].lower()}. Preparado?"))
    dialogue_index=0
    state="dialogue"

def advance_dialogue():
    global dialogue_index,state
    dialogue_index+=1
    if dialogue_index>=len(dialogue_lines):
        if dialogue_mode=="post_answer":
            if phase_ok>=PHASES[phase]["need"]: next_phase()
            else: new_question()
        else:
            new_question()

def begin_success_conversation():
    global dialogue_lines,dialogue_index,dialogue_mode,state,active_facts
    p=PHASES[phase]
    facts=CURIOSITIES[phase]
    cursor=curiosity_cursor[phase]
    fact=facts[cursor]
    curiosity_cursor[phase]=(cursor+1)%len(facts)
    active_facts=[fact]
    dialogue_lines=[
      (p["npc_name"],"Muito bem! Resolveste o enigma correctamente. Estás a avançar com confiança!"),
      (p["npc_name"],fact),
      ("Amil","Interessante! Não sabia desse detalhe da história de Moçambique."),
      (p["npc_name"],"É importante conhecer o país enquanto aprendemos. Vamos continuar a nossa conversa e a nossa aventura matemática!")
    ]
    dialogue_index=0
    dialogue_mode="post_answer"
    state="dialogue"

def next_phase():
    global phase,phase_ok,state,used
    if phase>=4: state="victory"; return
    phase+=1; phase_ok=0; state="world"; player.update(*SPAWN_POINTS[phase],34,42); update_npc_position(); sfx("porta.wav")

def answer(idx):
    global total,phase_ok,errors,state,feedback
    chosen=quiz["opts"][idx]; ok=chosen==quiz["a"]
    if ok: total+=1; phase_ok+=1; sfx("acerto.wav")
    else: errors+=1; sfx("erro.wav")
    # Os efeitos são canais separados; a trilha principal permanece em loop.
    if music_on and not pygame.mixer.music.get_busy():
        try: pygame.mixer.music.play(-1)
        except: pass
    feedback=(ok,chosen,quiz["why"])
    state="feedback"

def draw_hud():
    p=PHASES[phase]
    panel(screen,(18,14,1244,66),(28,24,23))
    screen.blit(F_HEAD.render(f"FASE {phase+1}/5  •  {p['name']}",True,GOLD),(36,25))
    screen.blit(F_SMALL.render(p["topic"],True,CREAM),(38,53))
    status=f"ACERTOS {phase_ok}/{p['need']}     TOTAL {total}/12     ERROS {errors}/5"
    screen.blit(F_TEXT.render(status,True,WHITE),(780,34))

def draw_world():
    p=PHASES[phase]; bg=backgrounds.get(p["bg"])
    if bg: screen.blit(bg,(0,0))
    else: screen.fill((65,105,110))
    tint=pygame.Surface((SW,SH),pygame.SRCALPHA); tint.fill((15,20,25,35)); screen.blit(tint,(0,0))
    update_npc_position()
    for x,y in [(400,545),(1080,550),(310,610)]:
        pygame.draw.ellipse(screen,(40,35,28,80),(x,y,65,18))
    portrait=npc_portraits.get(p["npc_name"])
    if portrait:
        pygame.draw.ellipse(screen,(28,35,29),(npc.centerx-35,npc.bottom-12,70,18))
        screen.blit(portrait,(npc.centerx-56,npc.bottom-145))
        # Indicador de interacção acima da personagem
        if near_npc():
            pygame.draw.circle(screen,(250,211,104),(npc.centerx,npc.bottom-160),15)
            screen.blit(F_HEAD.render("!",True,(45,35,25)),(npc.centerx-5,npc.bottom-174))
    else:
        pygame.draw.rect(screen,(120,90,65),npc)
    # Amil é desenhado a partir da folha animada; a caixa de colisão fica nos pés.
    if player_frames:
        frames=player_frames.get(facing,player_frames["down"])
        frame=frames[walk_frame if moving else 0]
        screen.blit(frame,(player.centerx-frame.get_width()//2,player.bottom-frame.get_height()+8))
    elif "amil_sprite.png" in sprites:
        screen.blit(sprites["amil_sprite.png"],(player.centerx-38,player.bottom-96))
    else:
        pygame.draw.rect(screen,(50,80,120),player)
    draw_hud()
    panel(screen,(18,600,1244,100),(28,24,23))
    if near_npc():
        msg=f"{p['npc_name']} ({p['npc_role']}): pressiona E para conversar."
        screen.blit(F_TEXT.render(msg,True,GOLD),(40,624))
    else:
        screen.blit(F_TEXT.render(f"Explora com WASD ou setas. Aproxima-te de {p['npc_name']} para falar (E).",True,CREAM),(40,624))
    screen.blit(F_SMALL.render("I — Diário     ESC — Pausa     M — Música     N — Efeitos",True,(210,205,190)),(40,662))
    panel(screen,(1080,95,165,100),(28,24,23))
    screen.blit(F_SMALL.render("MAPA",True,GOLD),(1095,105))
    pygame.draw.rect(screen,(80,105,92),(1095,130,135,48),border_radius=4)
    px=1100+int(max(0,min(SW,player.centerx))/SW*120)
    py=135+int(max(0,min(SH,player.centery))/SH*38)
    pygame.draw.circle(screen,(245,220,155),(px,py),5)

def draw_dialogue():
    draw_world()
    overlay=pygame.Surface((SW,SH),pygame.SRCALPHA); overlay.fill((5,8,12,95)); screen.blit(overlay,(0,0))
    name,line=dialogue_lines[dialogue_index]
    panel(screen,(70,470,1140,220),(24,34,38),GOLD,18)
    npc_name=PHASES[phase]["npc_name"]
    npc_img=npc_portraits.get(npc_name)
    amil_img=sprites.get("amil_sprite.png")
    if name=="Amil":
        if amil_img: screen.blit(pygame.transform.smoothscale(amil_img,(118,158)),(95,500))
        if npc_img: screen.blit(pygame.transform.smoothscale(npc_img,(108,145)),(1060,505))
    else:
        if npc_img: screen.blit(pygame.transform.smoothscale(npc_img,(118,158)),(95,500))
        if amil_img: screen.blit(pygame.transform.smoothscale(amil_img,(108,145)),(1060,505))
    screen.blit(F_HEAD.render(name.upper(),True,GOLD),(255,495))
    draw_text(screen,line,(255,535),F_TEXT,CREAM,760,leading=8)
    screen.blit(F_SMALL.render(f"CONVERSA {dialogue_index+1}/{len(dialogue_lines)}   •   E / ENTER — continuar",True,GOLD),(770,665))

def draw_quiz():
    draw_world()
    overlay=pygame.Surface((SW,SH),pygame.SRCALPHA); overlay.fill((10,10,12,170)); screen.blit(overlay,(0,0))
    panel(screen,(145,88,990,550),(25,38,42),GOLD,20)
    screen.blit(F_HEAD.render(f"DESAFIO • {PHASES[phase]['name'].upper()}",True,GOLD),(205,118))
    screen.blit(F_SMALL.render("CURIOSIDADE QUE INSPIRA O ENIGMA",True,GOLD),(205,158))
    draw_text(screen,quiz.get("context",""),(205,184),F_SMALL,(220,225,205),865,leading=4)
    qtext=quiz["s"]
    draw_text(screen,qtext,(205,245),F_TEXT,CREAM,865,leading=7)
    opts=quiz["opts"]
    for i,opt in enumerate(opts):
        col=i%2; row=i//2
        r=pygame.Rect(205+col*435,365+row*76,405,60)
        panel(screen,r,(85,55,38),(GOLD if i<4 else WHITE),10)
        screen.blit(F_TEXT.render(f"{'ABCD'[i]})  {opt}",True,WHITE),(r.x+20,r.y+17))
    screen.blit(F_SMALL.render("Clica numa opção para responder. H mostra uma pista.",True,(235,205,160)),(205,525))
    if show_hint:
        panel(screen,(205,555,870,50),(35,60,52),GREEN,8)
        screen.blit(F_SMALL.render("PISTA: "+quiz["hint"],True,WHITE),(220,570))

def draw_feedback():
    draw_world()
    overlay=pygame.Surface((SW,SH),pygame.SRCALPHA); overlay.fill((10,10,12,180)); screen.blit(overlay,(0,0))
    ok,chosen,why=feedback
    panel(screen,(180,145,920,420),(42,31,27),GREEN if ok else RED)
    heading="MUITO BEM, EXCELENTE!" if ok else "NÃO FOI DESTA VEZ"
    screen.blit(F_BIG.render(heading,True,(130,225,155) if ok else (255,160,135)),(225,180))
    screen.blit(F_HEAD.render((PHASES[phase]["npc_name"]+": Muito bem! Vamos ao próximo enigma.") if ok else "Vamos perceber a matemática:",True,GOLD),(225,240))
    draw_text(screen,why,(225,290),F_TEXT,CREAM,820,leading=8)
    screen.blit(F_SMALL.render("ENTER — continuar a conversa",True,GOLD),(225,510))

def draw_menu():
    bg=backgrounds.get("costa.png")
    if bg: screen.blit(bg,(0,0))
    else: screen.fill((35,55,65))
    overlay=pygame.Surface((SW,SH),pygame.SRCALPHA); overlay.fill((8,12,18,110)); screen.blit(overlay,(0,0))
    panel(screen,(260,80,760,555),(24,34,38),GOLD,22)
    screen.blit(F_TITLE.render("MISTÉRIOS DO ÍNDICO",True,GOLD),(405,135))
    screen.blit(F_HEAD.render("Uma aventura matemática por Moçambique",True,CREAM),(385,195))
    screen.blit(F_TEXT.render("Explora cinco destinos, conhece cinco personagens e resolve os enigmas.",True,WHITE),(360,270))
    for i,t in enumerate(["JOGAR","INSTRUÇÕES","SAIR"]):
        r=pygame.Rect(465,355+i*72,350,56); panel(screen,r,(99,62,35))
        screen.blit(F_HEAD.render(t,True,CREAM),(r.x+115,r.y+13))
    screen.blit(F_SMALL.render("ENTER para jogar  •  I para instruções  •  M para música",True,CREAM),(430,605))

def draw_journal():
    draw_world()
    overlay=pygame.Surface((SW,SH),pygame.SRCALPHA); overlay.fill((0,0,0,170)); screen.blit(overlay,(0,0))
    panel(screen,(260,110,760,500),(38,30,26))
    screen.blit(F_TITLE.render("DIÁRIO DE VIAGEM",True,GOLD),(420,140))
    for i,p in enumerate(PHASES):
        status="CONCLUÍDA" if i<phase else ("ACTUAL" if i==phase else "POR DESCOBRIR")
        screen.blit(F_TEXT.render(f"{i+1}. {p['name']} — {status}",True,CREAM),(320,220+i*58))
    screen.blit(F_SMALL.render("I ou ESC para fechar",True,GOLD),(320,555))

def draw_end(won):
    global particles,celebration_start
    bg=backgrounds.get("airport") if won else backgrounds.get(PHASES[min(phase,4)]["bg"])
    if bg: screen.blit(bg,(0,0))
    else: screen.fill((25,27,29))
    overlay=pygame.Surface((SW,SH),pygame.SRCALPHA); overlay.fill((5,8,15,145)); screen.blit(overlay,(0,0))
    now=pygame.time.get_ticks()
    if won:
        if not particles:
            celebration_start=now
            for _ in range(95):
                particles.append([random.randint(0,SW),random.randint(-SH,0),random.uniform(-55,55),random.uniform(75,210),random.randint(3,7),random.choice([(255,211,92),(255,244,190),(104,210,151),(120,190,255),(250,140,130)])])
        for p in particles:
            p[0]+=p[2]/60; p[1]+=p[3]/60
            if p[1]>SH+12: p[1]=random.randint(-100,-10); p[0]=random.randint(0,SW)
            pygame.draw.circle(screen,p[5],(int(p[0]),int(p[1])),p[4])
        pulse=1+0.035*math.sin(now/180)
        title="AVENTURA CONCLUÍDA!"
        title_surf=F_TITLE.render(title,True,(255,224,133))
        title_surf=pygame.transform.rotozoom(title_surf,0,pulse)
        panel(screen,(210,105,860,510),(24,39,37),GOLD,24)
        screen.blit(title_surf,title_surf.get_rect(center=(SW//2,175)))
        screen.blit(F_HEAD.render("PARABÉNS, AMIL!",True,(150,240,180)),(485,235))
        screen.blit(F_TEXT.render("Conseguiste atravessar Moçambique e resolver os 12 enigmas.",True,CREAM),(330,300))
        screen.blit(F_HEAD.render("PRÉMIO: EXPLORADOR DO ÍNDICO",True,GOLD),(390,365))
        # Amil celebra com pequenos saltos, usando o sprite de frente.
        hero=player_frames.get("down",[])
        if hero:
            jump=int(9+9*abs(math.sin(now/150)))
            frame=hero[(now//180)%4]
            screen.blit(pygame.transform.scale(frame,(90,116)),(SW//2-45,405-jump))
        screen.blit(F_SMALL.render("R — jogar novamente       ESC — sair",True,WHITE),(450,575))
    else:
        panel(screen,(260,150,760,420),(38,30,26),RED,20)
        screen.blit(F_TITLE.render("A AVENTURA TERMINOU",True,GOLD),(365,220))
        screen.blit(F_HEAD.render(f"Acertos: {total}    Erros: {errors}",True,CREAM),(475,310))
        screen.blit(F_TEXT.render("R — nova aventura       ESC — sair",True,WHITE),(450,410))

def draw_pause():
    draw_world()
    overlay=pygame.Surface((SW,SH),pygame.SRCALPHA); overlay.fill((0,0,0,180)); screen.blit(overlay,(0,0))
    panel(screen,(390,235,500,240),(38,30,26))
    screen.blit(F_TITLE.render("PAUSA",True,GOLD),(560,280))
    screen.blit(F_TEXT.render("ESC para continuar",True,CREAM),(510,365))

running=True
while running:
    dt=clock.tick(60)
    mx,my=pygame.mouse.get_pos()
    for ev in pygame.event.get():
        if ev.type==pygame.QUIT: running=False
        elif ev.type==pygame.KEYDOWN:
            if state=="menu":
                if ev.key==pygame.K_RETURN: reset()
                elif ev.key==pygame.K_i: state="instructions"
                elif ev.key==pygame.K_m:
                    music_on=not music_on
                    if music_on:
                        try: pygame.mixer.music.unpause()
                        except: pass
                    else:
                        try: pygame.mixer.music.pause()
                        except: pass
                elif ev.key==pygame.K_ESCAPE: running=False
            elif state=="world":
                if ev.key==pygame.K_ESCAPE: state="pause"
                elif ev.key==pygame.K_i: state="journal"
                elif ev.key==pygame.K_e and near_npc(): begin_dialogue()
                elif ev.key==pygame.K_m:
                    music_on=not music_on
                    try: pygame.mixer.music.unpause() if music_on else pygame.mixer.music.pause()
                    except: pass
                elif ev.key==pygame.K_n: sound_on=not sound_on
            elif state=="dialogue":
                if ev.key in (pygame.K_e,pygame.K_RETURN,pygame.K_SPACE): advance_dialogue()
                elif ev.key==pygame.K_ESCAPE: state="world"
            elif state=="quiz":
                if ev.key==pygame.K_h: show_hint=not show_hint
                elif ev.key==pygame.K_ESCAPE: state="world"
            elif state=="feedback":
                if ev.key==pygame.K_RETURN:
                    if errors>=5: state="defeat"
                    elif feedback and feedback[0]: begin_success_conversation()
                    else: new_question()
            elif state in ("pause","journal"):
                if ev.key in (pygame.K_ESCAPE,pygame.K_i): state="world"
            elif state=="instructions":
                if ev.key in (pygame.K_ESCAPE,pygame.K_RETURN): state="menu"
            elif state in ("victory","defeat"):
                if ev.key==pygame.K_r: reset()
                elif ev.key==pygame.K_ESCAPE: running=False
        elif ev.type==pygame.MOUSEBUTTONDOWN and ev.button==1:
            if state=="menu":
                if 355<my<407: reset()
                elif 427<my<480: state="instructions"
                elif 499<my<551: running=False
            elif state=="quiz":
                for i in range(4):
                    col=i%2; row=i//2
                    r=pygame.Rect(205+col*435,365+row*76,405,60)
                    if r.collidepoint(mx,my): answer(i)
            elif state=="feedback":
                if errors>=5: state="defeat"
                elif feedback and feedback[0]: begin_success_conversation()
                else: new_question()
    if state=="world":
        keys=pygame.key.get_pressed(); dx=dy=0.0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]: dx-=1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: dx+=1
        if keys[pygame.K_UP] or keys[pygame.K_w]: dy-=1
        if keys[pygame.K_DOWN] or keys[pygame.K_s]: dy+=1
        moving=(dx!=0 or dy!=0)
        if moving:
            length=math.hypot(dx,dy); dx/=length; dy/=length
            if abs(dx)>abs(dy): facing="right" if dx>0 else "left"
            else: facing="down" if dy>0 else "up"
            step_x=round(dx*speed*dt/1000); step_y=round(dy*speed*dt/1000)
            step_x=max(-4,min(4,step_x)); step_y=max(-4,min(4,step_y))
            candidate=player.copy(); candidate.x+=step_x
            if not blocked(candidate) and not foot_hitbox(candidate).colliderect(npc): player.x=candidate.x
            candidate=player.copy(); candidate.y+=step_y
            if not blocked(candidate) and not foot_hitbox(candidate).colliderect(npc): player.y=candidate.y
            walk_clock+=dt
            if walk_clock>=125:
                walk_frame=(walk_frame+1)%4; walk_clock=0
        else:
            walk_frame=0; walk_clock=0
    if state=="menu": draw_menu()
    elif state=="world": draw_world()
    elif state=="dialogue": draw_dialogue()
    elif state=="quiz": draw_quiz()
    elif state=="feedback": draw_feedback()
    elif state=="journal": draw_journal()
    elif state=="pause": draw_pause()
    elif state=="instructions":
        screen.fill((30,27,25)); panel(screen,(180,100,920,520),(38,30,26))
        screen.blit(F_TITLE.render("COMO JOGAR",True,GOLD),(510,140))
        lines=["WASD ou setas — mover o Amil em quatro direcções","Cada região tem uma personagem própria; aproxima-te e pressiona E","E / ENTER — avançar os diálogos","No desafio, clica numa das quatro respostas","H — pedir uma pista; I — diário; ESC — pausa","Cinco erros terminam a aventura. São necessários 12 acertos."]
        for i,line in enumerate(lines): screen.blit(F_TEXT.render(line,True,CREAM),(270,230+i*48))
        screen.blit(F_SMALL.render("ENTER ou ESC para voltar",True,GOLD),(270,540))
    elif state=="victory": draw_end(True)
    elif state=="defeat": draw_end(False)
    pygame.display.flip()
pygame.quit()
sys.exit()
