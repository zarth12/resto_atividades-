"""
VÍRUS DE BRINCADEIRA - 100% INOFENSIVO
Não apaga arquivos, não modifica o sistema, não se espalha,
não acessa a internet nem a webcam de verdade.
Apenas efeitos visuais/sonoros para assustar por um tempo maior.
"""

import tkinter as tk
from tkinter import font
import random
import time

# tenta importar som de beep (só funciona bem no Windows)
try:
    import winsound
    TEM_WINSOUND = True
except ImportError:
    TEM_WINSOUND = False

# ---------- CONFIGURAÇÕES ----------
DURACAO_TELA_ERRO = 5          # segundos na tela azul falsa
DURACAO_TERMINAL = 10          # segundos no terminal "hackeando"
DURACAO_CONTAGEM = 12          # segundos na contagem regressiva assustadora
REVELAR_NO_FINAL = True        # mostra mensagem "Era brincadeira!" no final


def tocar_beep(freq=800, dur=150):
    """Toca um beep curto, se possível."""
    if TEM_WINSOUND:
        try:
            winsound.Beep(freq, dur)
        except RuntimeError:
            pass
    # em outros sistemas, simplesmente ignora (sem som)


def tela_erro_falso(root, duracao):
    """Tela azul de erro crítico falsa."""
    janela = tk.Toplevel(root)
    janela.attributes("-fullscreen", True)
    janela.configure(bg="#0000AA")

    fonte_titulo = font.Font(family="Consolas", size=28, weight="bold")
    fonte_texto = font.Font(family="Consolas", size=16)

    tk.Label(janela, text=":(", font=font.Font(size=80),
              bg="#0000AA", fg="white").pack(pady=(60, 20))

    tk.Label(
        janela,
        text="Seu computador encontrou um problema e precisa reiniciar.",
        font=fonte_titulo, bg="#0000AA", fg="white", wraplength=900
    ).pack(pady=10)

    label_progresso = tk.Label(
        janela, text="Coletando informações de erro (0% concluído)",
        font=fonte_texto, bg="#0000AA", fg="white"
    )
    label_progresso.pack(pady=20)

    inicio = time.time()

    def atualizar_progresso():
        decorrido = time.time() - inicio
        pct = min(99, int((decorrido / duracao) * 100))
        label_progresso.config(text=f"Coletando informações de erro ({pct}% concluído)")
        if decorrido < duracao:
            janela.after(200, atualizar_progresso)

    atualizar_progresso()
    return janela


def efeito_texto_terminal(root, duracao):
    """Janela com texto tipo 'invasão' rolando rápido, cada vez mais rápido."""
    janela = tk.Toplevel(root)
    janela.attributes("-fullscreen", True)
    janela.configure(bg="black")

    texto = tk.Text(janela, bg="black", fg="lime",
                     font=("Consolas", 13), insertbackground="lime")
    texto.pack(fill="both", expand=True)

    linhas_falsas = [
        "Iniciando verificação de sistema...",
        "Acessando setor 0x00FF...",
        "Lendo arquivos protegidos...",
        "Criptografando dados temporários...",
        "Conectando ao servidor remoto 194.23.XX.XX...",
        "Analisando vulnerabilidades do sistema...",
        "Compilando processo em segundo plano...",
        "Localizando arquivos pessoais...",
        "Extraindo lista de contatos (simulação)...",
        "Ativando módulo de persistência...",
        "AVISO: acesso não autorizado detectado",
        "AVISO: firewall desativado (simulação)",
        "Sincronizando com nó C2 (simulação)...",
    ]

    inicio = time.time()
    intervalo = [180]  # vai diminuindo, ms

    def escrever():
        decorrido = time.time() - inicio
        if decorrido < duracao:
            linha = random.choice(linhas_falsas)
            hash_falso = "".join(random.choices("0123456789ABCDEF", k=16))
            texto.insert("end", f"{linha}  [{hash_falso}]\n")
            texto.see("end")
            if random.random() < 0.15:
                tocar_beep(random.choice([600, 900, 1200]), 80)
            # acelera o ritmo conforme o tempo passa
            intervalo[0] = max(30, intervalo[0] - 3)
            janela.after(intervalo[0], escrever)
        else:
            janela.destroy()

    escrever()
    return janela


def contagem_assustadora(root, duracao):
    """Tela vermelha piscante com contagem regressiva dramática (fake)."""
    janela = tk.Toplevel(root)
    janela.attributes("-fullscreen", True)
    janela.configure(bg="black")

    titulo = tk.Label(
        janela, text="⚠ ATENÇÃO ⚠",
        font=font.Font(size=40, weight="bold"), bg="black", fg="red"
    )
    titulo.pack(pady=(60, 10))

    subtitulo = tk.Label(
        janela,
        text="Arquivos corrompidos, tentando ajustar",
        font=font.Font(size=16), bg="black", fg="white", wraplength=900
    )
    subtitulo.pack(pady=10)

    contador_label = tk.Label(
        janela, text="", font=font.Font(family="Consolas", size=70, weight="bold"),
        bg="black", fg="red"
    )
    contador_label.pack(pady=40)

    nomes_falsos = [
        "ferias_praia.jpg", "curriculo.docx", "musica_favorita.mp3",
        "relatorio_final.xlsx", "foto_perfil.png", "video_engracado.mp4"
    ]
    lista_arquivos = tk.Label(
        janela, text="", font=("Consolas", 12), bg="black", fg="gray"
    )
    lista_arquivos.pack(pady=10)

    inicio = time.time()
    piscar = [True]

    def atualizar():
        decorrido = time.time() - inicio
        restante = max(0, duracao - decorrido)

        # cor piscando entre vermelho escuro e preto no fundo
        piscar[0] = not piscar[0]
        cor_fundo = "#220000" if piscar[0] else "black"
        janela.configure(bg=cor_fundo)
        titulo.configure(bg=cor_fundo)
        subtitulo.configure(bg=cor_fundo)
        contador_label.configure(bg=cor_fundo)
        lista_arquivos.configure(bg=cor_fundo)

        contador_label.config(text=f"{restante:0.1f}s")
        arquivo = random.choice(nomes_falsos)
        lista_arquivos.config(text=f"processando: {arquivo}  (#@%&*&##@)")

        if random.random() < 0.3:
            tocar_beep(random.choice([300, 500, 1500]), 100)

        if decorrido < duracao:
            janela.after(250, atualizar)
        else:
            janela.destroy()

    atualizar()
    return janela


def revelacao_final(root):
    """Mensagem final revelando a brincadeira."""
    janela = tk.Toplevel(root)
    janela.attributes("-fullscreen", True)
    janela.configure(bg="white")

    tk.Label(
        janela, text="Seus arquivos foram corrompidos",
        font=font.Font(size=32, weight="bold"), bg="white", fg="black"
    ).pack(pady=120)

    tk.Label(
        janela,
        text="Seus arquivos foram corrompidos, busque ajuda profissional para tentar recupera-los",
        font=font.Font(size=16), bg="white", fg="black", justify="center"
    ).pack()

 
def rodar_brincadeira():
    root = tk.Tk()
    root.withdraw()

    t_atual = 0

    # Etapa 1: tela azul falsa
    tela1 = tela_erro_falso(root, DURACAO_TELA_ERRO)
    root.after(DURACAO_TELA_ERRO * 1000, tela1.destroy)
    t_atual += DURACAO_TELA_ERRO

    # Etapa 2: terminal "hackeando", cada vez mais rápido
    root.after(t_atual * 1000, lambda: efeito_texto_terminal(root, DURACAO_TERMINAL))
    t_atual += DURACAO_TERMINAL

    # Etapa 3: contagem regressiva vermelha piscando
    root.after(t_atual * 1000, lambda: contagem_assustadora(root, DURACAO_CONTAGEM))
    t_atual += DURACAO_CONTAGEM

    # Etapa 4: revelação
    if REVELAR_NO_FINAL:
        root.after(t_atual * 1000, lambda: revelacao_final(root))
    else:
        root.after(t_atual * 1000, root.destroy)

    root.mainloop()


if __name__ == "__main__":
    rodar_brincadeira()
