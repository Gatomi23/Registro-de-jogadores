from time import sleep
import json
tot_jogadores = tot_gols = nome_magols = nome_megols = 0 
jog_megols = 10000000000000
jog_magols = -1
buscar = ""
endereço = r"C:\Users\Andra\OneDrive\Desktop\MP3\Registro de jogadores\Arquivo.json"
lista = []

try:
    with open(endereço, "r", encoding="utf-8") as arquivo:
        lista = json.load(arquivo)
except FileNotFoundError:
    lista = []

def cadastrar_jogador(n, q, g):
    dados = dict()
    dados["nome"] = n
    dados["quantidade de partidas"] = q
    dados["gols"] = g
    if q == 0:
        dados["media"] = g
    else:
        dados["media"] = g / q
    return dados

def tempo(n):
    sleep(n)

# Programa Principal
while True:
    print("""    [1] Cadastrar jogador
    [2] Ver jogadores cadastrados
    [3] Ver estatísticas
    [4] Buscar jogador
    [5] Excluir jogador
    [6] Sair""")
    o = int(input("Qual opção você escolhe? "))
    if o == 1:
        tempo(0.5)
        nome = str(input("Nome: ")).upper()
        tot_jogadores += 1
        
        quant = int(input("Quantidade de partidas: "))
        
        while quant < 0:
            print("NÃO ACEITADOS NÚMEROS NEGATIVOS NAS PARTIDAS, TENTE NOVAMENTE!")
            quant = int(input("Quantidade de partidas: "))

        gols = int(input("Quantidade de gols: "))
        while gols < 0:
            print("NÃO ACEITADOS NÚMEROS NEGATIVOS NOS GOLS, TENTE NOVAMENTE!")
            gols = int(input("Quantidade de gols: "))
            
        tot_gols += gols

        jogador = cadastrar_jogador(nome, quant, gols)

        if gols > jog_magols:
            jog_magols = gols
            nome_magols = nome
        if gols < jog_megols:
            jog_megols = gols
            nome_megols = nome

        lista.append(jogador)

    elif o == 2:
        if not lista:
            print("NENHUM JOGADOR CADASTRADO")
        else:
            for i, c in enumerate(lista, start=1):
                tempo(0.5) 
                print(f'Jogador {i}: {c["nome"]} | partidas: {c["quantidade de partidas"]} | gols: {c["gols"]} | media: {c["media"]}')
    elif o == 3:
        if not lista:
            print("NENHUM JOGADOR CADASTRADO")
        else:
            tempo(0.5)
            print("-==-==-==-> ESTATÍSTICAS DOS JOGADORES CADASTRADOS NESTA PARTIDA <-==-==-==-")
            tempo(0.5)
            print(f"Total de jogadores cadastrados: {tot_jogadores}")
            tempo(0.5)
            print(f"Total de todos os gols: {tot_gols}")
            tempo(0.5)
            print(f"Jogador com mais gol é {nome_magols}, com o total de {jog_magols} gols")
            tempo(0.5)
            print(f"Jogador com menos gol é {nome_megols}, com o total de {jog_megols} gols")
            media = soma = 0 
            tempo(0.5)
            for m in lista:
                soma += m["media"]
                
            if soma == 0 or tot_jogadores == 0:
                media = "INDEFINIDO"
            else:
                media = soma / tot_jogadores
            print(f"A media de gol por partida é de cada jogador é de {media}")
        
    elif o == 4:
        buscar = str(input("Qual jogador deseja enontrar? ")).upper()
        for usuario in lista:
            if usuario["nome"] == buscar:
                print(f"Nome: {usuario["nome"]} | Quantidade de partidadas: {usuario["quantidade de partidas"]} | Gols: {usuario["gols"]} | media: {usuario["media"]}")
                tempo(1)
                break
        else: 
            print(f"O jogador(a) {buscar} não foi encontrado, TENTE NOVAMENTE")
    elif o == 5:
        excluir_nome = str(input("Nome do jogador: ")).upper()
        for excluir in lista:
            if excluir["nome"] == excluir_nome:
                lista.remove(excluir)
                print("Excluido com sucesso")
                break
        else:
            print("Não foi possivel encontrar esse jogador")
                

    elif o == 6:
        with open(endereço, "w", encoding="utf-8") as arquivo:
            json.dump(lista, arquivo, indent=4, ensure_ascii=False)
        break
    else:
        print(f"ERRO! o número {o} não é valído, TENTE NOVAMENTE")
