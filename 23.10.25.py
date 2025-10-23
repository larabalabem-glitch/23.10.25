import random
import time

print("bem-vindo ao jogo de matematica!")
print("responda o maximo que puder. Digite `sair´ para encerrar.\n")

pontos = 0
rodada = 1

while true: 
    # gera dois números e uma operação aleatória 
    n1 = random.randint(1,10)
    n2 = random.randint(1,10)
    operacao = random.choice(["+","-","*"])
    
    # calcula o resultado certo
    if operacao == "+":
        resultado_certo = n1 + n2
    elif operacao == "-":
        resultado_certo = n1 - n2
    else:
        resultado_certo = n1 * n2 
        
    print(f"pergunta{rodada}: Quanto é {n1} {operacao} {n2}?")
    resposta = input("->")
    
    if resposta.lower() == "sair":
        break
    
    # verifica se é número 
    if not resposta.isdigit() and not (resposta.startswith("-") and resposta[1:].isdigit()):
        print("por favor, digite um número ou `sair´.")
    continue

    if int(resposta) == resultado_certo:
        pontos += 1
        print(" Correto!")
    else:
        print(f" Errado! a resposta certa era {resultado_certo}.")
    
    rodada += 1
    time.sleep(1)
    print("-"* 30)
    
print(f"\n fim do jogo! você fez {pontos} ponto(s).")
