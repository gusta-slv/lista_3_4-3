import numpy as np
import matplotlib.pyplot as plt

for u in [1.0, 2.0, 3.0, 5.0, 10.0, 20.0, 30., 50.0]:
    x , phi = np.loadtxt(f"resultados/phi_cds_u{u}.txt", unpack=True)
    x = np. concatenate(([0.0], x , [1.0]))
    phi = np.concatenate(([0.0], phi , [1.0]))
    plt.plot(x, phi, marker='o', label=f"u = {u}, Pe = {u*0.1:.1f}")
plt.xlabel("x")
plt.ylabel("fi")
plt.ylim(-2.0, 1.5)
plt.legend()
plt.grid(True)
plt.savefig("resultados/phi_cds_comparacao.png", dpi=150)
plt.show()

#Para os casos de Pe<=2, podemos ver que com o aumento da velocidade, a difusão começa a se tornar menos relevante, e deixamos de ver o comportamento de reta.
#Para Pe > 2, podemos ver as oscilações, próximas de x=1, que é a regiao em que temos uma mudança na condição do problema, que até então era muito próximo de 0 e salta para 1.