import matplotlib.pyplot as plt

# 1. Entrada única de dados
n = int(input("Digite o número de antenas: "))
d = float(input("Digite a distância entre as antenas: ").replace(",", "."))

# 2. Gera as posições automaticamente: [0, d, 2d, 3d, ...]
posicoes_x = [i * d for i in range(n)]
posicoes_y = [0] * n

# 3. Monta o gráfico
fig, ax = plt.subplots(figsize=(8, 3))
ax.plot(posicoes_x, posicoes_y, marker='o', markersize=8, linestyle='-', color='red')

# Rótulo acima de cada antena
for i, x in enumerate(posicoes_x):
    ax.annotate(f"A{i+1}\n({x:.1f})", (x, 0), textcoords="offset points", xytext=(0, 12), ha='center', fontweight='bold')

# Rótulo da distância igual no meio de cada trecho
for i in range(n - 1):
    meio_x = (posicoes_x[i] + posicoes_x[i+1]) / 2
    ax.annotate(f"{d:.1f}", (meio_x, 0), textcoords="offset points", xytext=(0, -16), ha='center', color='red')

# Ajustes visuais
ax.set_yticks([])
ax.set_ylim(-1, 1)
ax.set_title(f"{n} Antenas espaçadas a cada {d:.1f} (Total: {posicoes_x[-1]:.1f})")

ax.grid(True, axis='x', linestyle='--', alpha=0.6)

plt.tight_layout()
plt.show()
