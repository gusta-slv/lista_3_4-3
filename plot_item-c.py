import numpy as np
import matplotlib.pyplot as plt

for u in [1.0, 2.0, 3.0, 5.0, 10.0, 20.0, 30., 50.0]:
    x , phi = np.loadtxt(f"resultados/phi_expo_u{u}.txt", unpack=True)
    x_ex, phi_ex = np.loadtxt(f"resultados/exata_u{u}.txt", unpack=True)

    x = np. concatenate(([0.0], x , [1.0]))
    phi = np.concatenate(([0.0], phi , [1.0]))
    x_ex = np. concatenate(([0.0], x_ex , [1.0]))
    phi_ex = np.concatenate(([0.0], phi_ex , [1.0]))
    linha, = plt.plot(x ,phi, 'o--', label = f"Expo, u ={u}")
    plt.plot(x_ex, phi_ex, '-', color=linha.get_color(), label=f"Exata u={u}")
plt.xlabel("x")
plt.ylabel("fi")
plt.ylim(-2.0, 1.5)
plt.legend()
plt.grid(True)
plt.savefig("resultados/phi_expo_comparacao.png", dpi=150)
plt.show()

#Aqui podemos ver como a solução exata (linhas continuas) esta deiferente da soluçao numerica por UDS, devido à difusao.