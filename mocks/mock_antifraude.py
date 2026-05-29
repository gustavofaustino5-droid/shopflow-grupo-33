import time
import random

while True:

    resultado = random.choice([
        "pedido.aprovado_fraude",
        "pedido.aprovado_fraude",
        "pedido.aprovado_fraude",
        "pedido.bloqueado_fraude"
    ])

    print(f"Evento enviado: {resultado}")

    time.sleep(2)   