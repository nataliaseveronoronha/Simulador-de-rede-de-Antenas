import customtkinter as ctk
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.figure import Figure
#from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
#from matplotlib.figure import Figure
from matplotlib.patches import Rectangle, Wedge
from matplotlib.transforms import Affine2D



ctk.set_appearance_mode("light")        
ctk.set_default_color_theme("blue")


class Aplicativo(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Simulador de rede de Antenas")
        self.geometry("1000x800")

        # Grid: coluna 1 expande com a janela
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Barra lateral (coluna 0 - fixa)
        self.barra_lateral = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.barra_lateral.grid(row=0, column=0, sticky="nsew")

        # Container principal (coluna 1 - expansível)
        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        self.container.grid_columnconfigure(0, weight=1)
        self.container.grid_rowconfigure(0, weight=1)

        # Cria as telas (Frames) na mesma posição para sobrepor
        self.aba_linear = ctk.CTkFrame(self.container)
        self.aba_linear.grid(row=0, column=0, sticky="nsew")

        self.aba_planar = ctk.CTkFrame(self.container)
        self.aba_planar.grid(row=0, column=0, sticky="nsew")

        # Preenche cada parte
        self.construir_abalateral()
        self.construir_abalinear()
        self.construir_abaplanar()

        # Inicia mostrando a tela Linear
        self.ir_para_linear()

    # ─── BARRA LATERAL ────────────────────────────────────────────────────
    def construir_abalateral(self):
        self.label_titulo = ctk.CTkLabel(
            self.barra_lateral,
            text="Dados de Entrada",
            font=ctk.CTkFont(size=22, weight="bold"))
        self.label_titulo.pack(pady=(30, 20), padx=20)

        self.label_subtitulo = ctk.CTkLabel(
            self.barra_lateral, 
            text="Selecione o formato da Rede:",
            font=ctk.CTkFont(size=16))
        self.label_subtitulo.pack(pady=(0, 20), padx=20)

        self.botao_linear = ctk.CTkButton(
            self.barra_lateral,
            text="Linear",
            command=self.ir_para_linear,
            fg_color = "#AB0000",
            hover_color = "#F20000")
        self.botao_linear.pack(pady=10, padx=20, fill="x")

        self.botao_planar = ctk.CTkButton(
            self.barra_lateral,
            text="Planar",
            command=self.ir_para_planar,
            fg_color = "#AB0000",
            hover_color = "#F20000")
        self.botao_planar.pack(pady=10, padx=20, fill="x")

        self.switch_light = ctk.CTkSwitch(
            self.barra_lateral,
            text="Modo Claro",
            command=self.mudar_modo_light)
        self.switch_light.pack(pady=20, side="bottom")
        self.switch_light.select()

    # ─── ABA LINEAR ──────────────────────────────────────────────────────
    def construir_abalinear(self):
        lbl = ctk.CTkLabel(self.aba_linear, text="Dados da Rede Linear", font=ctk.CTkFont(size=18, weight="bold"))
        lbl.pack(pady=20)
    
        subtitulo = ctk.CTkLabel(
            self.aba_linear,
            text="Quantidade de elementos:",
            font=ctk.CTkFont(size=14))
        subtitulo.pack(pady=(0, 10))

        self.r1 = ctk.CTkEntry(
            self.aba_linear,
            placeholder_text="Digite a quantidade aqui...",
            width=250,
            height=35
        )
        self.r1.pack(pady=10)

        subtitulo = ctk.CTkLabel(
            self.aba_linear,
            text="Distância entre os elementos:",
            font=ctk.CTkFont(size=14))
        subtitulo.pack(pady=(0, 10))

        self.r2 = ctk.CTkEntry(
            self.aba_linear,
            placeholder_text="Digite a distância aqui...",
            width=250,
            height=35
        )
        self.r2.pack(pady=10)
    
        self.meu_botao = ctk.CTkButton(
            self.aba_linear,                  # Onde o botão vai aparecer
            text="Gerar Gráfico Linear",      # Texto escrito no botão
            command=self.acao_do_botao_linear,       
            width=200,                        # Largura
            height=40,                         # Altura
            fg_color = "#AB0000",
            hover_color = "#F20000"
        )
        self.meu_botao.pack(pady=15)

       #cria gráfico linear
        self.fig_linear = Figure(figsize=(8, 3), dpi=100)
        self.ax_linear = self.fig_linear.add_subplot(111) 
        self.canvas_linear = FigureCanvasTkAgg(self.fig_linear, master=self.aba_linear)



        # Texto que vai aparecer abaixo do gráfico, inicialmente oculto
        self.lbl_resultado_linear = ctk.CTkLabel(
            self.aba_linear,
            text="",
            font=ctk.CTkFont(size=15, weight="bold")
        )




    # ─── ABA PLANAR ──────────────────────────────────────────────────────
    def construir_abaplanar(self):
        lbl = ctk.CTkLabel(self.aba_planar, text="Dados da Rede Planar", font=ctk.CTkFont(size=18, weight="bold"))
        lbl.pack(pady=20)

        subtitulo = ctk.CTkLabel(
            self.aba_planar,
            text="Quantidade de elementos no eixo X:",
            font=ctk.CTkFont(size=14))
        subtitulo.pack(pady=(0, 10))

        self.r3 = ctk.CTkEntry(
            self.aba_planar,
            placeholder_text="Digite a quantidade aqui...",
            width=250,
            height=35
        )
        self.r3.pack(pady=10)       

        subtitulo = ctk.CTkLabel(
            self.aba_planar,
            text="Quantidade de elementos no eixo Y:",
            font=ctk.CTkFont(size=14))
        subtitulo.pack(pady=(0, 10))

        self.r4 = ctk.CTkEntry(
            self.aba_planar,
            placeholder_text="Digite a quantidade aqui...",
            width=250,
            height=35
        )        
        self.r4.pack(pady=10)

        subtitulo = ctk.CTkLabel(
            self.aba_planar,
            text="Espaçamento entre os elementos no eixo x:",
            font=ctk.CTkFont(size=14))
        subtitulo.pack(pady=(0, 10))

        self.r5 = ctk.CTkEntry(
            self.aba_planar,
            placeholder_text="Digite a distância aqui...",
            width=250,
            height=35
        )
        self.r5.pack(pady=10)

        subtitulo = ctk.CTkLabel(
            self.aba_planar,
            text="Espaçamento entre os elementos no eixo y:",
            font=ctk.CTkFont(size=14))
        subtitulo.pack(pady=(0, 10))

        self.r6 = ctk.CTkEntry(
            self.aba_planar,
            placeholder_text="Digite a distância aqui...",
            width=250,
            height=35
        )
        self.r6.pack(pady=10)

        self.meu_botao = ctk.CTkButton(
            self.aba_planar,                  # Onde o botão vai aparecer
            text="Gerar Gráfico Planar",      # Texto escrito no botão
            command=self.acao_do_botao_planar,
            width=200,                        # Largura
            height=40,                        # Altura
            fg_color="#AB0000",
            hover_color = "#F20000"
        )
        self.meu_botao.pack(pady=15)

        # cria gráfico planar
        self.fig_planar = Figure(figsize=(8, 3), dpi=100)
        self.ax_planar = self.fig_planar.add_subplot(111)
        self.canvas_planar = FigureCanvasTkAgg(self.fig_planar, master=self.aba_planar)
 
        # Texto que vai aparecer abaixo do gráfico, inicialmente oculto
        self.lbl_resultado_planar = ctk.CTkLabel(
            self.aba_planar,
            text="",
            font=ctk.CTkFont(size=15, weight="bold")
        )

        

    # ─── FUNCIONALIDADES ─────────────────────────────────────────────────
    def ir_para_linear(self):
        self.aba_linear.tkraise()  # Traz o frame Linear para frente
        #self.botao_linear.configure(fg_color="#F20000")   # Destaca botão ativo
        self.botao_planar.configure(fg_color="#AB0000")   # Deixa inativo neutro

    def ir_para_planar(self):
        self.aba_planar.tkraise()  # Traz o frame Planar para frente
        #self.botao_planar.configure(fg_color="#F20000")   # Destaca botão ativo
        self.botao_linear.configure(fg_color="#AB0000")   # Deixa inativo neutro

    def mudar_modo_light(self):
        modo = "Light" if self.switch_light.get() == 1 else "dark"
        ctk.set_appearance_mode(modo)

    def acao_do_botao_linear(self):
        try:
            # 1. Pega os valores das caixas de texto (usando "n" minúsculo como no seu código)
            n = int(self.r1.get().strip())
            d = float(self.r2.get().strip().replace(",", "."))
            
            if n <= 0:
                print("A quantidade de antenas deve ser maior que zero.")
                return
        except ValueError:
            print("Preencha os campos da Rede Linear corretamente.")
            return

        # Mostra o gráfico na tela ao clicar
        if not self.canvas_linear.get_tk_widget().winfo_ismapped():
            self.canvas_linear.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=10)

        # Limpa o desenho anterior antes de redesenhar
        self.ax_linear.clear()

        # Gera as posições automaticamente: [0, d, 2d, 3d, ...]
        posicoes_x = [i * d for i in range(n)]
        posicoes_y = [0] * n

        # Monta o gráfico no self.ax_linear
        self.ax_linear.plot(posicoes_x, posicoes_y, marker='o', markersize=8, linestyle='-', color='red')

        # Rótulo acima de cada antena
        for i, x in enumerate(posicoes_x):
            self.ax_linear.annotate(
                f"A{i+1}\n({x:.1f})", 
                (x, 0), 
                textcoords="offset points", 
                xytext=(0, 12), 
                ha='center', 
                fontweight='bold'
            )

        # Rótulo da distância igual no meio de cada trecho
        for i in range(n - 1):
            meio_x = (posicoes_x[i] + posicoes_x[i+1]) / 2
            self.ax_linear.annotate(
                f"{d:.1f}", 
                (meio_x, 0), 
                textcoords="offset points", 
                xytext=(0, -16), 
                ha='center', 
                color='red'
            )

        # Ajustes visuais
        self.ax_linear.set_yticks([])
        self.ax_linear.set_ylim(-1, 1)
        self.ax_linear.set_xlim(-d * 0.5, posicoes_x[-1] + d * 0.5)
        self.ax_linear.set_xlabel("Eixo X")
        self.ax_linear.set_title("Disposição da Rede Linear")
        self.ax_linear.grid(True, axis='x', linestyle='--', alpha=0.6)

        
        #self.ax_planar.set_ylim(-dy * 0.5, posicoes_y[-1] + dy * 0.5)
        #self.ax_planar.set_xlabel("Eixo X")
        #self.ax_planar.set_ylabel("Eixo Y")

        # Atualiza o gráfico na interface
        self.canvas_linear.draw()

        self.lbl_resultado_linear.configure(
            text=f"{n} Antenas espaçadas a cada {d:.1f} (Distância Total: {posicoes_x[-1]:.1f})"
        )

        # Exibe o texto na tela abaixo do gráfico
        if not self.lbl_resultado_linear.winfo_ismapped():
            self.lbl_resultado_linear.pack(pady=(5, 15))

        #print("Botão Linear clicado!")
    
    def acao_do_botao_planar(self):
        try:
            # 1. Pega os valores das caixas de texto 
            nx = int(self.r3.get().strip())
            ny = int(self.r4.get().strip())
            dx = float(self.r5.get().strip().replace(",", "."))
            dy = float(self.r6.get().strip().replace(",", "."))
            
            if nx <= 0 or ny <= 0:
                print("A quantidade de antenas deve ser maior que zero.")
                return
        except ValueError:
            print("Preencha os campos da Rede Planar corretamente.")
            return

        # Mostra o gráfico na tela ao clicar
        if not self.canvas_planar.get_tk_widget().winfo_ismapped():
            self.canvas_planar.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=10)
            
        # Limpa o desenho anterior antes de redesenhar
        self.ax_planar.clear()

        # Gera as coordenadas de cada eixo
        posicoes_x = [a * dx for a in range(nx)]
        posicoes_y = [b * dy for b in range(ny)]

        # Cria a grade 2D
        grade_x = [x for y in posicoes_y for x in posicoes_x]
        grade_y = [y for y in posicoes_y for x in posicoes_x]

        # Plota todas as antenas como pontos na grade
        self.ax_planar.scatter(grade_x, grade_y, s=70, color='red', zorder=3)

        # Rótulo A^{xy} acima de cada antena (ex: A¹¹, A²¹...)
        for b, y in enumerate(posicoes_y):
            for a, x in enumerate(posicoes_x):
                self.ax_planar.annotate(
                    f"$A^{{{a+1}{b+1}}}$\n({x:.1f}, {y:.1f})",
                    (x, y),
                    textcoords="offset points",
                    xytext=(0, 10),
                    ha='center',
                    fontsize=9,
                    fontweight='bold'
                )

        # Mostra a distância dx
        for a in range(nx - 1):
            meio_x = (posicoes_x[a] + posicoes_x[a+1]) / 2
            self.ax_planar.annotate(
                f"dx={dx:.1f}",
                (meio_x, posicoes_y[0]),
                textcoords="offset points",
                xytext=(0, -16),
                ha='center',
                color='blue',
                fontsize=8
            )

        # Mostra a distância dy
        for b in range(ny - 1):
            meio_y = (posicoes_y[b] + posicoes_y[b+1]) / 2
            self.ax_planar.annotate(
                f"dy={dy:.1f}",
                (posicoes_x[0], meio_y),
                textcoords="offset points",
                xytext=(-22, 0),
                va='center',
                color='green',
                fontsize=8
            )

        # Ajustes visuais com margem para os rótulos não cortarem
        self.ax_planar.set_xlim(-dx * 0.5, posicoes_x[-1] + dx * 0.5)
        self.ax_planar.set_ylim(-dy * 0.5, posicoes_y[-1] + dy * 0.5)
        self.ax_planar.set_xlabel("Eixo X")
        self.ax_planar.set_ylabel("Eixo Y")
        self.ax_planar.set_title("Disposição da Rede Planar")
        self.ax_planar.grid(True, linestyle='--', alpha=0.6)

        # Atualiza o gráfico na interface
        self.canvas_planar.draw()

        self.lbl_resultado_planar.configure(
            text=f"Rede {nx}x{ny} ({nx*ny} Antenas) | dx: {dx:.1f} | dy: {dy:.1f}"
        )

        # Exibe o texto na tela abaixo do gráfico
        if not self.lbl_resultado_planar.winfo_ismapped():
            self.lbl_resultado_planar.pack(pady=(5, 15))


if __name__ == "__main__":
    janela = Aplicativo()
    janela.mainloop()
