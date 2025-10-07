import pygame
import sys
import random

# Inicializar Pygame
pygame.init()

# Configuración de la pantalla
ANCHO, ALTO = 900, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("🎲 Adivina el Evento - Juego de Probabilidad")

# Colores
FONDO = (240, 248, 255)      # Azul claro
TEXTO = (30, 30, 50)
BOTON_SI = (46, 204, 113)
BOTON_NO = (231, 76, 60)
BOTON_FLECHA = (100, 150, 255)
BOTON_FLECHA_HOVER = (70, 120, 220)
INPUT_BG = (230, 230, 250)
RESULTADO_EXITO = (52, 152, 219)
RESULTADO_FRACASO = (230, 126, 34)

# Fuentes
fuente_titulo = pygame.font.SysFont("Arial", 48, bold=True)
fuente = pygame.font.SysFont("Arial", 28)
fuente_pequeña = pygame.font.SysFont("Arial", 22)
fuente_flecha = pygame.font.SysFont("Arial", 30, bold=True)

# Parámetros del juego
probabilidad_real = 0.4
intentos = 0
aciertos = 0
probabilidad_posterior = 0.0
ultimo_resultado = None
mostrar_resultado = False
tiempo_resultado = 0

# Probabilidad subjetiva
prob_subjetiva = 0.5
paso = 0.05

# Posicionamiento central
centro_x = ANCHO // 2

# Cuadro del valor numérico
valor_box = pygame.Rect(centro_x - 100, 340, 100, 60)  # Ancho 100

# Flechas: justo a la derecha del cuadro de valor
flecha_arriba = pygame.Rect(centro_x + 10, 340, 40, 30)   # Arriba
flecha_abajo = pygame.Rect(centro_x + 10, 370, 40, 30)    # Abajo

# Botones de predicción
boton_si = pygame.Rect(200, 480, 150, 60)
boton_no = pygame.Rect(550, 480, 150, 60)

# Reloj
reloj = pygame.time.Clock()

def dibujar_boton(rect, color, texto, hover=False, font=fuente):
    color_final = BOTON_FLECHA_HOVER if hover else color
    pygame.draw.rect(pantalla, color_final, rect, border_radius=6)
    pygame.draw.rect(pantalla, TEXTO, rect, 2, border_radius=6)
    txt = font.render(texto, True, (255, 255, 255))
    pantalla.blit(txt, (rect.x + (rect.width - txt.get_width()) // 2,
                        rect.y + (rect.height - txt.get_height()) // 2))

def dibujar_boton_prediccion(rect, color, texto, hover=False):
    if color == BOTON_SI:
        color_base = BOTON_SI
        color_hover = (39, 174, 96)
    else:
        color_base = BOTON_NO
        color_hover = (200, 50, 40)
    color_final = color_hover if hover else color_base
    pygame.draw.rect(pantalla, color_final, rect, border_radius=10)
    pygame.draw.rect(pantalla, TEXTO, rect, 2, border_radius=10)
    txt = fuente.render(texto, True, (255, 255, 255))
    pantalla.blit(txt, (rect.x + (rect.width - txt.get_width()) // 2,
                        rect.y + (rect.height - txt.get_height()) // 2))

def simular_evento():
    return random.random() < probabilidad_real

ejecutando = True
while ejecutando:
    mouse_pos = pygame.mouse.get_pos()
    hover_si = boton_si.collidepoint(mouse_pos)
    hover_no = boton_no.collidepoint(mouse_pos)
    hover_up = flecha_arriba.collidepoint(mouse_pos)
    hover_down = flecha_abajo.collidepoint(mouse_pos)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

        if evento.type == pygame.MOUSEBUTTONDOWN:
            if flecha_arriba.collidepoint(evento.pos):
                prob_subjetiva = min(1.0, prob_subjetiva + paso)
                prob_subjetiva = round(prob_subjetiva, 2)
            elif flecha_abajo.collidepoint(evento.pos):
                prob_subjetiva = max(0.0, prob_subjetiva - paso)
                prob_subjetiva = round(prob_subjetiva, 2)
            elif boton_si.collidepoint(evento.pos):
                intentos += 1
                resultado_real = simular_evento()
                ultimo_resultado = resultado_real
                if True == resultado_real:
                    aciertos += 1
                probabilidad_posterior = aciertos / intentos
                mostrar_resultado = True
                tiempo_resultado = pygame.time.get_ticks()
            elif boton_no.collidepoint(evento.pos):
                intentos += 1
                resultado_real = simular_evento()
                ultimo_resultado = resultado_real
                if False == resultado_real:
                    aciertos += 1
                probabilidad_posterior = aciertos / intentos
                mostrar_resultado = True
                tiempo_resultado = pygame.time.get_ticks()

    if mostrar_resultado and pygame.time.get_ticks() - tiempo_resultado > 2000:
        mostrar_resultado = False

    pantalla.fill(FONDO)

    # Título
    titulo = fuente_titulo.render("🎯 Adivina el Evento", True, TEXTO)
    pantalla.blit(titulo, (ANCHO // 2 - titulo.get_width() // 2, 30))

    # Instrucciones
    instruccion = fuente_pequeña.render(
        f"El evento ocurre con probabilidad real del {probabilidad_real*100:.0f}%. "
        "Ajusta tu creencia y predice si ocurrirá.",
        True, TEXTO
    )
    pantalla.blit(instruccion, (50, 100))

    # Etiqueta
    label = fuente_pequeña.render("Tu creencia (probabilidad subjetiva):", True, TEXTO)
    pantalla.blit(label, (centro_x - label.get_width() // 2, 300))

    # Cuadro del valor numérico
    pygame.draw.rect(pantalla, INPUT_BG, valor_box, border_radius=10)
    pygame.draw.rect(pantalla, (180, 180, 220), valor_box, 2, border_radius=10)
    valor_texto = fuente.render(f"{prob_subjetiva:.2f}", True, TEXTO)
    pantalla.blit(valor_texto, (valor_box.x + (valor_box.width - valor_texto.get_width()) // 2,
                                valor_box.y + (valor_box.height - valor_texto.get_height()) // 2))

    # Flechas a la derecha del valor
    dibujar_boton(flecha_arriba, BOTON_FLECHA, "▲", hover_up, fuente_flecha)
    dibujar_boton(flecha_abajo, BOTON_FLECHA, "▼", hover_down, fuente_flecha)

    # Botones de predicción
    dibujar_boton_prediccion(boton_si, BOTON_SI, "SÍ", hover_si)
    dibujar_boton_prediccion(boton_no, BOTON_NO, "NO", hover_no)

    # Estadísticas
    stats_y = 540
    if intentos > 0:
        stat1 = fuente_pequeña.render(f"Intentos: {intentos}", True, TEXTO)
        stat2 = fuente_pequeña.render(f"Aciertos: {aciertos}", True, TEXTO)
        stat3 = fuente_pequeña.render(f"Prob. a posteriori: {probabilidad_posterior:.2f}", True, TEXTO)
        pantalla.blit(stat1, (50, stats_y))
        pantalla.blit(stat2, (250, stats_y))
        pantalla.blit(stat3, (450, stats_y))

    # Resultado temporal
    if mostrar_resultado:
        color_res = RESULTADO_EXITO if ultimo_resultado else RESULTADO_FRACASO
        msg = "✅ ¡El evento ocurrió!" if ultimo_resultado else "❌ El evento NO ocurrió"
        resultado_txt = fuente.render(msg, True, color_res)
        pantalla.blit(resultado_txt, (ANCHO // 2 - resultado_txt.get_width() // 2, 450))

    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
sys.exit()