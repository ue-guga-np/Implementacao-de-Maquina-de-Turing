# Implementar um simulador de máquina de turing conforme a especificação do arquivo .json anexado.
# Entradas: um arquivo de especificações (json) e um arquivo de problema (txt)
# Saídas: um arquivo com a saída (fita em txt) e o aviso indicando se aceita ou rejeita na linha de comando (1 aceita ou 0 rejeita)

from json import load

resultado = 0
posi_atual = 0

with open("especific.json", "r", encoding="utf-8") as instrucao:        # abre arquivo de especificações
    especific = load(instrucao)

estado_atual = especific["initial"]

with open("entrada.txt", "r", encoding="utf-8") as texto:               # abre o arquivo de problema
    problema = list(texto.read().strip())
    problema.append(especific["white"])

while(True):                                                    # realiza todo o trabalho da máquina

    encontrou_func = False
    for i in especific["transitions"]:    

        if estado_atual == i["from"]:                                   # encontrou estado atual nas transições
            if problema[posi_atual] in i["read"]:                       # encontrou função correspondente

                problema[posi_atual] = i["write"]
                posi_atual = posi_atual + 1 if (i["dir"] == "R") else posi_atual - 1
                estado_atual = i["to"]
                encontrou_func = True
                break

    if not encontrou_func:                                              # caso não exista a função nas transições - rejeita
        resultado = 0
        break
    
    if estado_atual in especific["final"]:                              # chegou ao estado final - aceita
        resultado = 1
        break

problema.pop()
with open("saida.txt", "w", encoding="utf-8") as saida:                 # cria o arquivo de saída
    saida.write("".join(problema) + "\n")
    saida.write(str(resultado))
