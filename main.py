import pygame
import sys

# --- IMPORTAÇÕES E INICIALIZAÇÃO ---
pygame.init()
LARGURA = 800
ALTURA = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Meu Jogo 2D - O Início")
clock = pygame.time.Clock()

# --- CONFIGURAÇÕES GERAIS E CORES ---
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERDE = (0, 255, 0)
VERMELHO = (255, 0, 0)
AZUL = (0, 0, 255)
AMARELO = (255, 255, 0)
CIANO = (0, 255, 255)
ROXO = (128, 0, 128)
LARANJA = (255, 165, 0)

# VARIÁVEIS DE ESTADO DO JOGO
estado_atual = "MENU"
dificuldade = "NORMAL"
pontuacao = 0
vida_jogador = 1

# VARIÁVEIS DO JOGADOR, FÍSICA E TIROS
vel_x = 300
vel_y = 0
gravidade = 2800
forca_pulo = -700
no_chao = True
ultima_direcao = 1

balas = []
vel_tiro = 800
cor_bala = BRANCO
stamina_maxima = 100.0
stamina_atual = stamina_maxima
custo_tiro = 25.0
taxa_recarga = 40.0
pode_atirar = True

fase_atual = 1
powerup_atual = None
tipo_dash_ativo = None
timer_dash = 0
debug_mode = False

# SISTEMA DE FASES E LEVEL DESIGN 
def carregar_fase(fase):
    plats, paredes, inims, pups = [], [], [], []
    porta = None
    vel_inimigo = 80

    if fase == 1:
        plats = [
            pygame.Rect(0, 550, LARGURA-100, 50),
            pygame.Rect(50, 480, 80, 10),
            pygame.Rect(350, 410, 80, 10),
            pygame.Rect(550, 340, 80, 10),
            pygame.Rect(350, 260, 80, 10),
            pygame.Rect(100, 180, 80, 10)
        ]
        inims = [
            {"rect": pygame.Rect(350, 395, 15, 15), "vel": vel_inimigo, "dir": 1, "limite_esq": 350, "limite_dir": 430}
        ]
        pups = [
            {"rect": pygame.Rect(200, 430, 10, 10), "tipo": "DASH"},
            {"rect": pygame.Rect(480, 350, 10, 10), "tipo": "DASH"},
            {"rect": pygame.Rect(480, 300, 10, 10), "tipo": "CIMA"},
            {"rect": pygame.Rect(240, 200, 10, 10), "tipo": "CIMA"}
        ]
        porta = pygame.Rect(130, 150, 20, 30)
        
    elif fase == 2:
        plats = [
            pygame.Rect(50, 480, 70, 10),
            pygame.Rect(300, 480, 65, 10),
            pygame.Rect(550, 480, 60, 10),
            pygame.Rect(550, 280, 55, 10),
            pygame.Rect(300, 280, 50, 10),
            pygame.Rect(50, 280, 45, 10),
            pygame.Rect(70, 80, 40, 10)
        ]
        inims = [
            {"rect": pygame.Rect(320, 465, 15, 15), "vel": vel_inimigo, "dir": 1, "limite_esq": 300, "limite_dir": 365},
            {"rect": pygame.Rect(570, 465, 15, 15), "vel": vel_inimigo, "dir": -1, "limite_esq": 550, "limite_dir": 610},
            {"rect": pygame.Rect(320, 265, 15, 15), "vel": vel_inimigo, "dir": -1, "limite_esq": 300, "limite_dir": 350}
        ]
        pups = [
            {"rect": pygame.Rect(180, 450, 10, 10), "tipo": "DASH"},
            {"rect": pygame.Rect(430, 450, 10, 10), "tipo": "DASH"},
            {"rect": pygame.Rect(585, 380, 10, 10), "tipo": "CIMA"},
            {"rect": pygame.Rect(450, 250, 10, 10), "tipo": "DASH"},
            {"rect": pygame.Rect(200, 250, 10, 10), "tipo": "DASH"},
            {"rect": pygame.Rect(85, 180, 10, 10), "tipo": "CIMA"}
        ]
        porta = pygame.Rect(80, 50, 20, 30)
        
    elif fase == 3:
        plats = [
            pygame.Rect(0, 550, 250, 50),
            pygame.Rect(50, 350, 80, 10),
            pygame.Rect(160, 180, 80, 10),
            pygame.Rect(320, 250, 100, 10),
            pygame.Rect(400, 450, 80, 10),
            pygame.Rect(540, 550, 80, 50),   
            pygame.Rect(650, 380, 80, 10),
            pygame.Rect(550, 220, 80, 10),
            pygame.Rect(700, 100, 80, 10)
        ]
        paredes = [
            pygame.Rect(250, 250, 40, 350),
            pygame.Rect(500, 0, 40, 420)
        ]
        inims = [
            {"rect": pygame.Rect(150, 535, 15, 15), "vel": vel_inimigo, "dir": 1, "limite_esq": 100, "limite_dir": 230},
            {"rect": pygame.Rect(350, 235, 15, 15), "vel": vel_inimigo, "dir": -1, "limite_esq": 320, "limite_dir": 400},
            {"rect": pygame.Rect(680, 365, 15, 15), "vel": vel_inimigo, "dir": 1, "limite_esq": 650, "limite_dir": 710}
        ]
        pups = [
            {"rect": pygame.Rect(100, 510, 10, 10), "tipo": "CIMA"},
            {"rect": pygame.Rect(90, 310, 10, 10), "tipo": "CIMA"},
            {"rect": pygame.Rect(600, 510, 10, 10), "tipo": "CIMA"},
            {"rect": pygame.Rect(690, 340, 10, 10), "tipo": "CIMA"},
            {"rect": pygame.Rect(610, 170, 10, 10), "tipo": "DASH"}
        ]
        porta = pygame.Rect(730, 70, 20, 30)
        
    elif fase == 4:
        plats = [
            pygame.Rect(40, 480, 30, 10),
            pygame.Rect(280, 450, 20, 10),
            pygame.Rect(500, 450, 30, 10),
            pygame.Rect(700, 150, 20, 10),
            pygame.Rect(350, 150, 20, 10),
            pygame.Rect(100, 100, 40, 10)
        ]
        paredes = [
            pygame.Rect(580, 250, 20, 350),
            pygame.Rect(200, 0, 20, 250)
        ]
        inims = [
            {"rect": pygame.Rect(505, 435, 15, 15), "vel": 20, "dir": 1, "limite_esq": 500, "limite_dir": 515},
            {"rect": pygame.Rect(352, 135, 15, 15), "vel": 10, "dir": 1, "limite_esq": 350, "limite_dir": 355}
        ]
        pups = [
            {"rect": pygame.Rect(160, 430, 10, 10), "tipo": "DASH"},
            {"rect": pygame.Rect(400, 400, 10, 10), "tipo": "DASH"},
            {"rect": pygame.Rect(510, 360, 10, 10), "tipo": "CIMA"},
            {"rect": pygame.Rect(600, 175, 10, 10), "tipo": "CIMA"},
            {"rect": pygame.Rect(610, 100, 10, 10), "tipo": "DASH"},
            {"rect": pygame.Rect(352, 100, 10, 10), "tipo": "DASH"}, 
            {"rect": pygame.Rect(180, 280, 20, 20), "tipo": "CIMA"}
        ]
        porta = pygame.Rect(110, 70, 20, 30)

    fundo_camadas = []
    prefixo_fundo = "a" * fase
    for i in range(1, 10):
        try:
            img = pygame.image.load(f"{prefixo_fundo}{i}.png").convert_alpha()
            img = pygame.transform.scale(img, (LARGURA, ALTURA))
            fundo_camadas.append({"img": img, "scroll": 0, "vel": i * 15})
        except Exception:
            pass
            
    return plats, paredes, inims, pups, porta, fundo_camadas

# CARREGAMENTO DE ASSETS (IMAGENS E FONTES)
# Lista de animações
jogador_animacoes = {
    "IDLE": [],
    "RUN": [],
    "JUMP": [],
    "DOUBLEJUMP": []
}
# Começa parado
animacao_atual = "IDLE"
frame_atual = 0.0 
vel_animacao = 10.0 #10 quadros por segundo
                                    #qtd de quadros da sprite / tamanho do sprite  
def carregar_spritesheet(nome_arquivo, colunas, tamanho_final=(40, 40)):
    # Esta função "recorta" uma imagem que contém todos os frames de uma animação desenhados lado a lado
    frames = []
    try:
        sheet = pygame.image.load(nome_arquivo).convert_alpha()
        largura = sheet.get_width() // colunas # Descobre a largura de apenas 1 quadro
        altura = sheet.get_height()
        #adiciona cada quadro da sprite a lista de frames da animação
        for i in range(colunas):
            rect_frame = pygame.Rect(i * largura, 0, largura, altura)
            frame = sheet.subsurface(rect_frame)
            frame = pygame.transform.scale(frame, tamanho_final) # Redimensiona caso seja muito pequeno ou muito grande
            frames.append(frame)
    except Exception as e:
        print(f"Aviso: Imagem '{nome_arquivo}' não encontrada.")
    return frames

jogador_animacoes["RUN"] = carregar_spritesheet("Punk_run.png", 6)
jogador_animacoes["JUMP"] = carregar_spritesheet("Punk_jump.png", 4)
jogador_animacoes["DOUBLEJUMP"] = carregar_spritesheet("Punk_doublejump.png", 6)
jogador_animacoes["IDLE"] = carregar_spritesheet("Punk_idle.png", 4)

inimigo_frames = carregar_spritesheet("enemy_walk.png", 4, (40, 40))
frame_inimigo_atual = 0.0

# sprites fixos
try:
    img_chao = pygame.image.load("Tile_50.png").convert_alpha()
except Exception:
    img_chao = None
    print("Aviso: Imagem 'Tile_50.png' não encontrada. Usando bloco verde.")

try:
    img_parede = pygame.image.load("Tile_24.png").convert_alpha()
except Exception:
    img_parede = None
    print("Aviso: Imagem 'Tile_24.png' não encontrada. Usando bloco verde.")

try:
    img_cristal = pygame.image.load("green_crystal.png").convert_alpha()
    img_cristal = pygame.transform.scale(img_cristal, (20, 20))
except Exception:
    img_cristal = None
    print("Aviso: Imagem 'green_crystal.png' não encontrada.")

try:
    img_cristal_rosa = pygame.image.load("pink_crystal.png").convert_alpha()
    img_cristal_rosa = pygame.transform.scale(img_cristal_rosa, (20, 20))
except Exception:
    img_cristal_rosa = None
    print("Aviso: Imagem 'pink_crystal.png' não encontrada.")

try:
    img_porta = pygame.image.load("door.png").convert_alpha()
    img_porta = pygame.transform.scale(img_porta, (40, 60))
except Exception:
    img_porta = None
    print("Aviso: Imagem 'door.png' não encontrada.")

jogador = pygame.Rect(50, 450, 20, 20)
plataformas, paredes, inimigos, powerups, porta, fundo_camadas = carregar_fase(fase_atual)

fonte = pygame.font.SysFont(None, 48)
fonte_pequena = pygame.font.SysFont(None, 24)

# --- LOOP PRINCIPAL DO JOGO ---
while True:
    # tempo que passou desde o último frame
    dt = clock.tick(60) / 1000.0

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:
            if estado_atual == "MENU":
                if evento.key == pygame.K_1 or evento.key == pygame.K_2:
                    if evento.key == pygame.K_1:
                        dificuldade = "NORMAL"
                    else:
                        dificuldade = "HARDCORE"
                    fase_atual = 1
                    pontuacao = 0
                    vida_jogador = 1
                    vel_y = 0
                    balas.clear() 
                    stamina_atual = stamina_maxima
                    pode_atirar = True
                    powerup_atual = None
                    tipo_dash_ativo = None
                    timer_dash = 0
                    plataformas, paredes, inimigos, powerups, porta, fundo_camadas = carregar_fase(fase_atual)
                    jogador.topleft = (50, 450)
                    estado_atual = "JOGANDO"
                    
            elif estado_atual == "JOGANDO":
                if evento.key == pygame.K_ESCAPE:
                    estado_atual = "GAMEOVER"
                elif evento.key == pygame.K_SPACE:
                    if pode_atirar and stamina_atual >= custo_tiro:
                        nova_bala = pygame.Rect(jogador.centerx, jogador.centery - 3, 6, 6)
                        balas.append({"rect": nova_bala, "dir": ultima_direcao})
                        stamina_atual -= custo_tiro
                        if stamina_atual < custo_tiro:
                            pode_atirar = False
                elif evento.key == pygame.K_w:
                    if no_chao:
                        vel_y = forca_pulo
                        no_chao = False
                    elif powerup_atual == "DASH":
                        vel_y = forca_pulo - 150
                        timer_dash = 0.25
                        tipo_dash_ativo = "DASH"
                        powerup_atual = None
                    elif powerup_atual == "CIMA": 
                        vel_y = forca_pulo - 450
                        timer_dash = 0.25
                        tipo_dash_ativo = "CIMA"
                        powerup_atual = None
                elif evento.key == pygame.K_f:
                    debug_mode = not debug_mode
                elif evento.key == pygame.K_l:
                    fase_atual += 1
                    if fase_atual > 4:
                        estado_atual = "MENU"
                    else:
                        plataformas, paredes, inimigos, powerups, porta, fundo_camadas = carregar_fase(fase_atual)
                        jogador.topleft = (50, 450)
                        vel_y = 0
                        balas.clear()
                        powerup_atual = None
                        tipo_dash_ativo = None
                        timer_dash = 0
            elif estado_atual == "GAMEOVER":
                if evento.key == pygame.K_r:
                    if dificuldade == "HARDCORE":
                        fase_atual = 1
                        pontuacao = 0
                    vida_jogador = 1
                    vel_y = 0
                    balas.clear()
                    stamina_atual = stamina_maxima
                    pode_atirar = True
                    powerup_atual = None
                    tipo_dash_ativo = None
                    timer_dash = 0
                    plataformas, paredes, inimigos, powerups, porta, fundo_camadas = carregar_fase(fase_atual)
                    jogador.topleft = (50, 450)
                    estado_atual = "JOGANDO"

    # ATUALIZAÇÃO DO FUNDO DA TELA 
    tela.fill(PRETO)
    
    if fundo_camadas:
        for camada in fundo_camadas:
            if estado_atual == "JOGANDO":
                camada["scroll"] -= camada["vel"] * dt
            
            if camada["scroll"] <= -LARGURA:
                camada["scroll"] = 0
                
            tela.blit(camada["img"], (camada["scroll"], 0))
            tela.blit(camada["img"], (camada["scroll"] + LARGURA, 0))

    # LÓGICA E RENDERIZAÇÃO DOS ESTADOS DO JOGO
    if estado_atual == "MENU":
        texto_titulo = fonte.render("CELESTIRO", True, BRANCO)
        texto_instrucao1 = fonte_pequena.render("Pressione '1' para modo NORMAL", True, BRANCO)
        texto_instrucao2 = fonte_pequena.render("Pressione '2' para modo HARDCORE", True, VERMELHO)
        tela.blit(texto_titulo, (LARGURA//2 - 100, ALTURA//2 - 50))
        tela.blit(texto_instrucao1, (LARGURA//2 - 130, ALTURA//2 + 10))
        tela.blit(texto_instrucao2, (LARGURA//2 - 130, ALTURA//2 + 40))

    elif estado_atual == "JOGANDO":
        teclas = pygame.key.get_pressed()
        
        mov_x = 0
        if timer_dash > 0:
            timer_dash -= dt
            if tipo_dash_ativo == "DASH":
                mov_x = 700 * ultima_direcao * dt
        else:
            if teclas[pygame.K_a]:
                mov_x = -vel_x * dt
                ultima_direcao = -1
            if teclas[pygame.K_d]:
                mov_x = vel_x * dt
                ultima_direcao = 1
                
        jogador.x += mov_x
        
        # ESCOLHA DE QUAL ANIMAÇÃO TOCAR 
        nova_animacao = "IDLE"
        if timer_dash > 0 or not no_chao:
            nova_animacao = "DOUBLEJUMP"
        elif mov_x != 0:
            nova_animacao = "RUN"
            
        # Se mudamos a ação (ex: estávamos correndo e agora paramos), reiniciamos o contador de quadros para começar do 0
        if nova_animacao != animacao_atual:
            animacao_atual = nova_animacao
            frame_atual = 0.0
            
        # PROGRESSÃO DOS QUADROS
        frames_da_animacao = jogador_animacoes[animacao_atual]
        if frames_da_animacao:
            frame_atual += vel_animacao * dt 
            # se for pulo, a imagem não fica repetindo, ela congela no último quadro do pulo
            if animacao_atual in ["JUMP", "DOUBLEJUMP"] and frame_atual >= len(frames_da_animacao):
                frame_atual = len(frames_da_animacao) - 1
            # Já para outras animações, se passar do limite, volta para o quadro 0 (fazendo um Loop)
            elif frame_atual >= len(frames_da_animacao):
                frame_atual = 0.0
        
        if inimigo_frames:
            frame_inimigo_atual += vel_animacao * dt
            if frame_inimigo_atual >= len(inimigo_frames):
                frame_inimigo_atual = 0.0

        # colisões horizontais 
        for parede in paredes:
            if jogador.colliderect(parede):
                if mov_x > 0:
                    jogador.right = parede.left
                elif mov_x < 0:
                    jogador.left = parede.right

        vel_y += gravidade * dt
        mov_y = vel_y * dt
        jogador.y += mov_y

        no_chao = False
        for plat in plataformas:
            if jogador.colliderect(plat):
                if vel_y >= 0:
                    jogador.bottom = plat.top
                    vel_y = 0
                    no_chao = True
                    
        for parede in paredes:
            if jogador.colliderect(parede):
                if mov_y > 0:
                    jogador.bottom = parede.top
                    vel_y = 0
                    no_chao = True
                elif mov_y < 0:
                    jogador.top = parede.bottom
                    vel_y = 0

        # colisões com inimigos
        for inimigo in inimigos[:]:
            inimigo["rect"].x += inimigo["vel"] * inimigo["dir"] * dt
            if inimigo["rect"].left <= inimigo["limite_esq"] or inimigo["rect"].right >= inimigo["limite_dir"]:
                inimigo["dir"] *= -1

            if jogador.colliderect(inimigo["rect"]):
                vida_jogador = 0
                estado_atual = "GAMEOVER"

        if jogador.top > ALTURA:
            vida_jogador = 0
            estado_atual = "GAMEOVER"
        
        # colisões dos tiros (remove se a bala sair do mapa ou colidir)
        for bala in balas[:]:
            bala["rect"].x += vel_tiro * bala["dir"] * dt

            inimigo_atingido = None
            for inimigo in inimigos:
                if bala["rect"].colliderect(inimigo["rect"]):
                    inimigo_atingido = inimigo
                    break
            if inimigo_atingido:
                pontuacao += 100
                inimigos.remove(inimigo_atingido)
                balas.remove(bala)
                continue
                
            atingiu_parede = False
            for parede in paredes:
                if bala["rect"].colliderect(parede):
                    atingiu_parede = True
                    break
            if atingiu_parede:
                balas.remove(bala)
                continue

            if bala["rect"].right < 0 or bala["rect"].left > LARGURA:
                balas.remove(bala)
                
        if stamina_atual < stamina_maxima:
            stamina_atual += taxa_recarga * dt
            if stamina_atual >= stamina_maxima:
                stamina_atual = stamina_maxima
                pode_atirar = True
        
        # colisão com powerups        
        for p in powerups[:]:
            if jogador.colliderect(p["rect"]):
                if powerup_atual is None:
                    powerup_atual = p["tipo"]
                    powerups.remove(p)

        #passar de fase
        if porta and jogador.colliderect(porta):
            fase_atual += 1
            if fase_atual > 4:
                estado_atual = "MENU"
            else:
                plataformas, paredes, inimigos, powerups, porta, fundo_camadas = carregar_fase(fase_atual)
                jogador.topleft = (50, 450)
                vel_y = 0
                balas.clear()
                powerup_atual = None
                tipo_dash_ativo = None
                timer_dash = 0
        
        #Elementos do mapa
        for plat in plataformas:
            if img_chao:
                img_esticada = pygame.transform.scale(img_chao, (plat.width, plat.height))
                tela.blit(img_esticada, plat.topleft)
            else:
                pygame.draw.rect(tela, VERDE, plat)
                
        for parede in paredes:
            if img_parede:
                img_esticada = pygame.transform.scale(img_parede, (parede.width, parede.height))
                tela.blit(img_esticada, parede.topleft)
            else:
                pygame.draw.rect(tela, VERDE, parede)
            
        # --- DESENHO DO PERSONAGEM ANIMADO ---
        frames_da_animacao = jogador_animacoes[animacao_atual]
        if frames_da_animacao:
            imagem_atual = frames_da_animacao[int(frame_atual)] 
            pos_y = jogador.bottom - 40 
            
            if ultima_direcao == -1:
                pos_x = jogador.centerx - 20 - 5 
                img_virada = pygame.transform.flip(imagem_atual, True, False)
                tela.blit(img_virada, (pos_x, pos_y))
            else:
                pos_x = jogador.centerx - 20 + 5 
                tela.blit(imagem_atual, (pos_x, pos_y))
        else:
            pygame.draw.rect(tela, AZUL, jogador)

        for inimigo in inimigos:
            if inimigo_frames:
                img_inimigo = inimigo_frames[int(frame_inimigo_atual)]
                pos_x = inimigo["rect"].centerx - 20
                pos_y = inimigo["rect"].bottom - 40
                if inimigo["dir"] == -1:
                    img_virada = pygame.transform.flip(img_inimigo, True, False)
                    tela.blit(img_virada, (pos_x, pos_y))
                else:
                    tela.blit(img_inimigo, (pos_x, pos_y))
            else:
                pygame.draw.rect(tela, VERMELHO, inimigo["rect"])
        
        for bala in balas:
            pygame.draw.rect(tela, cor_bala, bala["rect"])
            
        if porta:
            if img_porta:
                pos_x = porta.centerx - 20
                pos_y = porta.bottom - 60
                tela.blit(img_porta, (pos_x, pos_y))
            else:
                pygame.draw.rect(tela, ROXO, porta)
                
        for p in powerups:
            if p["tipo"] == "DASH" and img_cristal:
                pos_x = p["rect"].centerx - 10
                pos_y = p["rect"].centery - 10
                tela.blit(img_cristal, (pos_x, pos_y))
            elif p["tipo"] == "CIMA" and img_cristal_rosa:
                pos_x = p["rect"].centerx - 10
                pos_y = p["rect"].centery - 10
                tela.blit(img_cristal_rosa, (pos_x, pos_y))
            else:
                cor_p = CIANO if p["tipo"] == "DASH" else LARANJA
                pygame.draw.rect(tela, cor_p, p["rect"])
                
        # DEBUG MODE
        if debug_mode:
            pygame.draw.rect(tela, AMARELO, jogador, 2)
            for plat in plataformas:
                pygame.draw.rect(tela, VERMELHO, plat, 2)
            for parede in paredes:
                pygame.draw.rect(tela, VERMELHO, parede, 2)
            for inimigo in inimigos:
                pygame.draw.rect(tela, VERMELHO, inimigo["rect"], 2)
            for bala in balas:
                pygame.draw.rect(tela, VERDE, bala["rect"], 2)
            for p in powerups:
                pygame.draw.rect(tela, AMARELO, p["rect"], 2)
            if porta:
                pygame.draw.rect(tela, AZUL, porta, 2)
        
        texto_hud = fonte_pequena.render(f"FASE: {fase_atual} | VIDA: {vida_jogador} | PONTOS: {pontuacao}", True, BRANCO)
        tela.blit(texto_hud, (10, 10))
        
        texto_poder = "NENHUM"
        cor_poder = BRANCO
        if powerup_atual == "DASH":
            texto_poder = "DASH (LADO)"
            cor_poder = CIANO
        elif powerup_atual == "CIMA":
            texto_poder = "DASH (CIMA)"
            cor_poder = LARANJA
            
        texto_dash = fonte_pequena.render(f"POWERUP: {texto_poder}", True, cor_poder)
        tela.blit(texto_dash, (LARGURA - 200, 10))
        
        cor_stamina = AMARELO if pode_atirar else VERMELHO
        largura_barra = 150
        pygame.draw.rect(tela, cor_stamina, (10, 40, (stamina_atual / stamina_maxima) * largura_barra, 15))
        pygame.draw.rect(tela, BRANCO, (10, 40, largura_barra, 15), 2)

    elif estado_atual == "GAMEOVER":
        texto_go = fonte.render("VOCÊ MORREU", True, VERMELHO)
        if dificuldade == "HARDCORE":
            texto_restart = fonte_pequena.render("Pressione 'R' para reiniciar da fase 1", True, BRANCO)
        else:
            texto_restart = fonte_pequena.render("Pressione 'R' para reiniciar a fase atual", True, BRANCO)
        tela.blit(texto_go, (LARGURA//2 - 120, ALTURA//2 - 50))
        tela.blit(texto_restart, (LARGURA//2 - 140, ALTURA//2 + 20))

    pygame.display.update()
