
import tkinter as tk

# CONFIGURAÇÕES
janela = tk.Tk()
janela.title("Smart City - Semáforo Inteligente")
janela.geometry("1000x650")
janela.configure(bg="#182230")

tk.Label(
    janela,
    text="SMART TRAFFIC SYSTEM",
    font=("Arial", 26, "bold"),
    bg="#182230",
    fg="white"
).pack(pady=15)

canvas = tk.Canvas(
    janela,
    width=900,
    height=400,
    bg="#668967",
    highlightthickness=0
)
canvas.pack()

# VARIÁVEIS DO SISTEMA
fase = "verde"
ocupado = False
acessivel = False
pedestre_y = 345
carro_x = 0
segundos = 0

# RUA
canvas.create_rectangle(
    0, 100, 900, 300,
    fill="#41464d", outline=""
)

# Calçadas
canvas.create_rectangle(
    0, 75, 900, 100,
    fill="#b5b5b5", outline=""
)

canvas.create_rectangle(
    0, 300, 900, 325,
    fill="#b5b5b5", outline=""
)

# Divisão da pista
for x in range(0, 900, 60):
    if x < 390 or x > 480:
        canvas.create_rectangle(
            x, 198, x + 30, 202,
            fill="#efce63", outline=""
        )

# Faixa de pedestres
for y in range(105, 300, 25):
    canvas.create_rectangle(
        420, y, 480, y + 15,
        fill="white", outline=""
    )

# Linha de parada
canvas.create_rectangle(
    395, 105, 400, 195,
    fill="white", outline=""
)

# SEMÁFORO DE VEÍCULOS
canvas.create_rectangle(
    350, 5, 400, 120,
    fill="#111827", outline=""
)

vermelho = canvas.create_oval(
    360, 12, 390, 42, fill="#633333"
)

amarelo = canvas.create_oval(
    360, 47, 390, 77, fill="#665522"
)

verde = canvas.create_oval(
    360, 82, 390, 112, fill="#22c55e"
)

# SEMÁFORO DE PEDESTRES
canvas.create_rectangle(
    500, 330, 590, 375,
    fill="#111827", outline=""
)

ped_vermelho = canvas.create_oval(
    510, 337, 540, 367, fill="#ef4444"
)

ped_verde = canvas.create_oval(
    550, 337, 580, 367, fill="#225533"
)

# STATUS
status = tk.Label(
    janela,
    text="Sistema ativo | Trânsito livre",
    font=("Arial", 14),
    bg="#182230",
    fg="#22c55e"
)
status.pack(pady=10)

contador = tk.Label(
    janela,
    text="Aguardando sensores",
    font=("Arial", 16, "bold"),
    bg="#182230",
    fg="white"
)
contador.pack()

# DESENHAR CARRO
def desenhar_carro():
    canvas.delete("carro")

    x = carro_x
    y = 130

    canvas.create_rectangle(
        x + 10, y - 4, x + 28, y + 48,
        fill="#171717", tags="carro"
    )

    canvas.create_rectangle(
        x + 62, y - 4, x + 80, y + 48,
        fill="#171717", tags="carro"
    )

    canvas.create_rectangle(
        x, y, x + 90, y + 44,
        fill="#3498db", outline="",
        tags="carro"
    )

    canvas.create_rectangle(
        x + 25, y + 5, x + 65, y + 39,
        fill="#a9d6e5", outline="",
        tags="carro"
    )

    canvas.create_rectangle(
        x + 84, y + 4, x + 90, y + 13,
        fill="#fff8bc", tags="carro"
    )

    canvas.create_rectangle(
        x + 84, y + 31, x + 90, y + 40,
        fill="#fff8bc", tags="carro"
    )


# MOVIMENTAÇÃO DO CARRO
def mover_carro():
    global carro_x

    if fase == "verde":
        carro_x += 4

    elif carro_x >= 395:
        # Veículo que já passou da linha
        # continua até desocupar a rua.
        carro_x += 4

    elif carro_x + 90 < 395:
        carro_x = min(carro_x + 4, 305)

    if carro_x > 920:
        carro_x = -100

    desenhar_carro()
    janela.after(30, mover_carro)


# DESENHAR PEDESTRE OU CADEIRANTE
def desenhar_pedestre():
    canvas.delete("pessoa")

    x = 450
    y = pedestre_y

    if acessivel:
        # Roda da cadeira
        canvas.create_oval(
            x - 16, y - 4,
            x + 16, y + 28,
            outline="#ffffff",
            width=4, tags="pessoa"
        )

        # Cabeça
        canvas.create_oval(
            x - 7, y - 32,
            x + 7, y - 18,
            fill="#f4c9a8",
            tags="pessoa"
        )

        # Corpo e pernas
        canvas.create_line(
            x, y - 18, x, y + 5,
            x + 18, y + 5,
            x + 24, y + 22,
            fill="#38bdf8", width=7,
            tags="pessoa"
        )

    else:
        # Cabeça
        canvas.create_oval(
            x - 8, y - 30,
            x + 8, y - 14,
            fill="#f4c9a8",
            tags="pessoa"
        )

        # Corpo
        canvas.create_line(
            x, y - 14, x, y + 10,
            fill="#38bdf8", width=8,
            tags="pessoa"
        )

        # Braços
        canvas.create_line(
            x - 15, y - 5,
            x + 15, y - 5,
            fill="#f4c9a8", width=4,
            tags="pessoa"
        )

        # Pernas
        canvas.create_line(
            x - 10, y + 25,
            x, y + 10,
            x + 10, y + 25,
            fill="#172554", width=5,
            tags="pessoa"
        )


# CONTROLAR SEMÁFOROS
def alterar_semaforo(nova_fase):
    global fase

    fase = nova_fase

    canvas.itemconfig(
        vermelho,
        fill="#ef4444" if fase == "vermelho"
        else "#633333"
    )

    canvas.itemconfig(
        amarelo,
        fill="#facc15" if fase == "amarelo"
        else "#665522"
    )

    canvas.itemconfig(
        verde,
        fill="#22c55e" if fase == "verde"
        else "#225533"
    )


# SENSOR DE VEÍCULOS
def detectar_veiculo():
    if not ocupado:
        status.config(
            text="Veículo detectado | Trânsito liberado",
            fg="#22c55e"
        )


# SENSOR DE PEDESTRES
def solicitar_travessia(mobilidade=False):
    global ocupado, acessivel, pedestre_y

    if ocupado:
        return

    ocupado = True
    acessivel = mobilidade
    pedestre_y = 345

    desenhar_pedestre()

    alterar_semaforo("amarelo")

    status.config(
        text="Pedestre detectado | Preparando travessia",
        fg="#facc15"
    )

    contador.config(
        text="Acessibilidade ativada"
        if acessivel else "Pedestre aguardando"
    )

    janela.after(3000, parar_veiculos)


# PARAR VEÍCULOS
def parar_veiculos():
    alterar_semaforo("vermelho")

    status.config(
        text="Sinal vermelho | Verificando segurança",
        fg="#ef4444"
    )

    janela.after(2000, verificar_faixa)


# SENSOR VIRTUAL DA FAIXA
def verificar_faixa():
    carro_na_faixa = (
        carro_x < 480 and carro_x + 90 > 420
    )

    if carro_na_faixa:
        janela.after(100, verificar_faixa)
    else:
        liberar_pedestre()


# LIBERAR PEDESTRE
def liberar_pedestre():
    global segundos

    canvas.itemconfig(
        ped_vermelho, fill="#633333"
    )

    canvas.itemconfig(
        ped_verde, fill="#22c55e"
    )

    segundos = 20 if acessivel else 10

    status.config(
        text="Travessia acessível liberada"
        if acessivel else "Travessia liberada",
        fg="#22c55e"
    )

    atualizar_contador()
    mover_pedestre()


# ANIMAÇÃO DA TRAVESSIA
def mover_pedestre():
    global pedestre_y

    velocidade = 0.5 if acessivel else 1.0

    if pedestre_y > 45:
        pedestre_y -= velocidade
        desenhar_pedestre()

        janela.after(30, mover_pedestre)

    else:
        canvas.delete("pessoa")
        finalizar_travessia()


# CONTAGEM REGRESSIVA
def atualizar_contador():
    global segundos

    if not ocupado or fase != "vermelho":
        return

    if segundos > 0:
        contador.config(
            text=f"Tempo de travessia: {segundos}s"
        )

        segundos -= 1
        janela.after(1000, atualizar_contador)

    else:
        contador.config(
            text="Sensor verificando fim da travessia"
        )


# FINALIZAR TRAVESSIA
def finalizar_travessia():
    canvas.itemconfig(
        ped_verde, fill="#225533"
    )

    canvas.itemconfig(
        ped_vermelho, fill="#ef4444"
    )

    status.config(
        text="Sensor: faixa desocupada",
        fg="#facc15"
    )

    contador.config(text="Intervalo de segurança")

    janela.after(2000, liberar_veiculos)


def liberar_veiculos():
    global ocupado

    ocupado = False
    alterar_semaforo("verde")

    status.config(
        text="Sistema ativo | Trânsito livre",
        fg="#22c55e"
    )

    contador.config(text="Aguardando sensores")


# PAINEL DE CONTROLE
painel = tk.Frame(janela, bg="#182230")
painel.pack(pady=12)

tk.Button(
    painel,
    text="Detectar veículo",
    command=detectar_veiculo,
    width=20,
    bg="#2563eb",
    fg="white"
).pack(side="left", padx=8)

tk.Button(
    painel,
    text="Detectar pedestre",
    command=solicitar_travessia,
    width=20,
    bg="#16a34a",
    fg="white"
).pack(side="left", padx=8)

tk.Button(
    painel,
    text="Travessia acessível",
    command=lambda: solicitar_travessia(True),
    width=20,
    bg="#7c3aed",
    fg="white"
).pack(side="left", padx=8)

# INICIAR SIMULAÇÃO
mover_carro()
janela.mainloop()
