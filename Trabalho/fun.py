def get_numero(string): #Não deixa o usuario não escolher um numero
    while True:
        x = input(string)

        try:
            x = int(x)
            return(x)
        except:
            print(f"Digite um numero!\n")

def get_data(string): #Não deixa o usuario não escolher uma data
    print(string)
    while True:
        ano = get_numero("Digite o ano: ")

        if ano < 1000 or ano > 9999:
            print("Valor não aceito (digite um valor entre 1000 e 9999)")
        else:
            print("")
            break
        
    while True:
        mes = get_numero("Digite o mes: ")

        if mes < 1 or mes > 12:
            print("Valor não aceito (digite um valor entre 1 e 12)")
        else:
            print("")
            break
    
    while True:
        dia = get_numero("Digite o dia: ")

        if mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12:
            # Meses com 31 dias
            if dia < 1 or dia > 31:
                print("Valor não aceito (digite um valor entre 1 e 31)")
            else:
                print("")
                break

        elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
            # Meses com 30 dias
            if dia < 1 or dia > 30:
                print("Valor não aceito (digite um valor entre 1 e 30)")
            else:
                print("")
                break

        elif mes == 2:
            if (ano % 4 == 0) and (ano % 100 != 0 or ano % 400 == 0) :
                # Ano bissexto (29 dias)
                if dia < 1 or dia > 29:
                    print("Valor não aceito (digite um valor entre 1 e 29)")
                else:
                    print("")
                    break

            else:
                # Ano não bissexto (28 dias)
                if dia < 1 or dia > 28:
                    print("Valor não aceito (digite um valor entre 1 e 28)")
                else:
                    print("")
                    break

    if dia < 10:
        dia = str(f"0{dia}")
    if mes < 10:
        mes = str(f"0{mes}")
    return(f"{dia}/{mes}/{ano}")

def get_hora(string):
    print(string)
    print("Digite a hora e os minutos em sequência (HH/MM)")
    while True:

        hora = get_numero("H: ")

        if hora > 23 or hora < 0:
            print("Digite um numero entre 0 e 23!")
        else:
            break
    
    while True:

        minuto = get_numero("M: ")

        if minuto > 59 or minuto < 0:
            print("Digite um numero entre 0 e 59")
        else:
            break
    
    if hora < 10:
        hora = f"0{hora}"
    if minuto < 10:
        minuto = f"0{minuto}"
    return(f"{hora}:{minuto}")

def barra_separacao(): #Jeito rapido de melhorar a aparencia do programa
    print(f"-" * 40)
    
def limpar_console(): #Jeito rapido de melhorar a aparencia do programa
    print(f"\n" * 40)
    
def Existe_Arquivo(nome, local):
    import os
    caminho_completo = os.path.join(local, nome)
    return os.path.exists(caminho_completo)
    
def resgatar_dados_pilotos(arquivo):

    pilotos_lista = []
    
    pilotos_dados=open(arquivo ,'r')
    for linha in pilotos_dados:
        piloto = linha.split(";")

        emails = piloto[5].split(",")
        telefones = piloto[6].split(",")

        dic = {"registro": int(piloto[0]),
        "nome": piloto[1],
        "data_nasc": piloto[2],
        "sexo": piloto[3],
        "curso": piloto[4],
        "emails" : emails,
        "telefones" : telefones}

        pilotos_lista.append(dic)

    pilotos_dados.close()
    return(pilotos_lista)

def resgatar_dados_voos(arquivo):

    voos_lista = []

    voos_dados=open(arquivo, 'r')
    for linha in voos_dados:
        voo = linha.split(";")
        escalas = voo[6].split(",")

        dic = {"nmr_voo": int(voo[0]),
        "cidade_origem": voo[1],
        "cidade_destino": voo[2],
        "distancia": voo[3],
        "tempo_medio": voo[4],
        "aeronave": voo[5],
        "Escalas": escalas}

        voos_lista.append(dic)
    
    voos_dados.close()
    return voos_lista

def resgatar_dados_viagens(arquivo):

    viagens_lista = []

    viagens_dados=open(arquivo, 'r')
    for linha in viagens_dados:
        dados = linha.split(";")
        ocorrencias = dados[6].split(",")

        dic = {"nmr_voo": int(dados[0]),
            "piloto": dados[1],
            "data_saida": dados[2],
            "hora_saida": dados[3],
            "data_chegada": dados[4],
            "hora_chegada": dados[5],
            "ocorrencias": ocorrencias}

        viagens_lista.append(dic)

    viagens_dados.close()
    return viagens_lista

def get_email(texto):
    while True:
        email = input(texto).strip()

        if email == "-1":
            return False

        # Regras básicas: deve ter um @ e um . depois do @, e não pode conter espaços
        if "@" in email and " " not in email:
            partes = email.split("@")
            if len(partes) == 2:
                nome, dominio = partes
                if len(nome) > 0 and "." in dominio:
                    return email

        print("E-mail inválido. Exemplo válido: exemplo@dominio.com\n")

def get_telefone(texto):
    while True:
        telefone = input(texto).strip()

        if telefone == "-1":
            return False

        # Remove todos os caracteres não numéricos
        numeros = telefone.replace("-", "").replace(" ", "").replace("(", "").replace(")", "")

        if 10 <= len(numeros) <= 11:
            if len(numeros) == 10:
                    # Ex: 1199999999 vira: (11)9999-9999
                return f"({numeros[:2]}){numeros[2:6]}-{numeros[6:]}"
            elif len(numeros) == 11:
                    # Ex: 11999999999 vira: (11)99999-9999
                return f"({numeros[:2]}){numeros[2:7]}-{numeros[7:]}"
        
        print("Telefone inválido. Digite no formato (00)9999-9999, (00)99999-9999, 00111112222, 0011112222\n")

def calcular_idade(data_nasc_str):
    from datetime import datetime
    data_nasc = datetime.strptime(data_nasc_str, "%d/%m/%Y")
    hoje = datetime.today()
    idade = hoje.year - data_nasc.year - ((hoje.month, hoje.day) < (data_nasc.month, data_nasc.day))
    return idade