import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


fig, ax = plt.subplots(figsize=(9, 5))


for u in [1.0, 2.0, 3.0, 5.0, 10.0, 20.0, 30., 50.0]:
    x, phi = np.loadtxt(f"resultados/phi_uds_u{u}.txt", unpack=True)
    x_ex, phi_ex = np.loadtxt(f"resultados/exata_u{u}.txt", unpack=True)


    x = np.concatenate(([0.0], x, [1.0]))
    phi = np.concatenate(([0.0], phi, [1.0]))
    x_ex = np.concatenate(([0.0], x_ex, [1.0]))
    phi_ex = np.concatenate(([0.0], phi_ex, [1.0]))


    linha, = ax.plot(x, phi, 'o--', label=f"u = {u}")
    ax.plot(x_ex, phi_ex, '-', color=linha.get_color())   # sem label


# Duas entradas extras explicando os estilos de linha
estilos = [Line2D([], [], color="k", ls="--", marker="o", label="UDS"),
           Line2D([], [], color="k", ls="-", label="Exata")]
handles, labels = ax.get_legend_handles_labels()
ax.legend(handles + estilos, labels + ["UDS", "Exata"],
          loc="center left", bbox_to_anchor=(1.02, 0.5))


ax.set_xlabel("x")
ax.set_ylabel("φ")
ax.set_ylim(-0.05, 1.05)
ax.grid(True)
fig.tight_layout()
fig.savefig("resultados/phi_uds_comparacao.png", dpi=150, bbox_inches="tight")
plt.show()



