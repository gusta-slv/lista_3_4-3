import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(9, 5))

u = 10.0
x_ex, phi_ex = np.loadtxt(f"resultados/exata_u{u}.txt", unpack=True)
ax.plot(x_ex, phi_ex, 'k-', label="Exata")

for N, m in zip([5, 10, 50], ['o', 's', 'x']):
    x, phi = np.loadtxt(f"resultados/phi_expo_u{u}_N_{N}.txt", unpack=True)

    x = np.concatenate(([0.0], x, [1.0]))
    phi = np.concatenate(([0.0], phi, [1.0]))

    ax.plot(x, phi, m, mfc="none", label=f"Exponencial, {N} volumes (Pe_Δx = {u/N:.1f})")

ax.legend(loc="center left", bbox_to_anchor=(1.02, 0.5))

ax.set_xlabel("x")
ax.set_ylabel("φ")
ax.set_title(f"u = {u}")
ax.set_ylim(-0.05, 1.05)
ax.grid(True)
fig.tight_layout()
fig.savefig("resultados/phi_expo_comparacao_malhas.png", dpi=150, bbox_inches="tight")
plt.show()

# Os pontos do esquema exponencial caem sobre a solução exata para qualquer malha:
# em 1D, sem termo fonte e com propriedades constantes, o perfil exponencial usado
# na interpolação é a própria solução da equação, então o erro de truncamento é nulo
# e o resultado independe de Δx.



