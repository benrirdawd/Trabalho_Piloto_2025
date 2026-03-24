def listar_viagens(lista_viagens, especifico):

    viagem_x_voo = False
    viagem_x_piloto = False
    viagem_x_data_saida = False
    viagem_x_hora_saida = False
    flag_achado = False

    if len(lista_viagens) == 0:
        print(f"Não há nenhuma viagem registrado!")
    else:
        if especifico == True:
            viagem_x_voo = get_numero("Número do Voo: ")
            viagem_x_piloto = input("Piloto: ")
            viagem_x_data_saida = get_data(f"\n Data da Saída \n")
            viagem_x_hora_saida = get_hora("Hora Saída: ")
            
            limpar_console()

        for viagem in lista_viagens:
            if (viagem_x_voo == viagem["nmr_voo"] and
                viagem_x_piloto.lower() == viagem["piloto"].lower() and
                viagem_x_data_saida == viagem["data_saida"] and
                viagem_x_hora_saida == viagem["hora_saida"]) or especifico == False:

                print("")

                print(f"Número do Voo : {viagem['nmr_voo']}")
                print(f"Piloto : {viagem['piloto']}")
                print(f"Data da Saída : {viagem['data_saida']}")
                print(f"Hora Saída : {viagem['hora_saida']}")
                print(f"Data da Chegada : {viagem['data_chegada']}")
                print(f"Hora Chegada : {viagem['hora_chegada']}")

                ocorrencias = ' | '.join(map(str, viagem["ocorrencias"]))

                print(f"Ocorrências : {ocorrencias}")
                flag_achado = True
        
        if flag_achado == False:
            print("Nenhuma viagem com esse registro foi encontrado")

def adicionar_viagem(lista_viagens, arquivo_viagens):
    print("Adicionar Nova Viagem\n")

    while True:
        nova_viagem = {}

        nova_viagem["nmr_voo"] = get_numero("Número do voo: ")
        nova_viagem["piloto"] = input("Nome do piloto: ")
        nova_viagem["data_saida"] = get_data("Data da saída: ")
        nova_viagem["hora_saida"] = get_hora("Hora da saída: ")

        # Verifica se a viagem já existe na lista
        viagem_existente = False
        for viagem in lista_viagens:
            if (
                int(nova_viagem["nmr_voo"]) == int(viagem["nmr_voo"]) and
                nova_viagem["piloto"].lower() == viagem["piloto"].lower() and
                nova_viagem["data_saida"] == viagem["data_saida"] and
                nova_viagem["hora_saida"] == viagem["hora_saida"]
            ):
                viagem_existente = True
                break

        if viagem_existente:
            print("")
            print("Viagem já existente! Insira os dados novamente.")
            print("")
        else:
            break

    nova_viagem["data_chegada"] = get_data("Data da chegada: ")
    nova_viagem["hora_chegada"] = get_hora("Hora da chegada: ")

    ocorrencias = []
    while True:
        ocorrencia = input("Digite uma ocorrência (-1 para terminar): ")
        if ocorrencia == "-1":
            break
        ocorrencias.append(ocorrencia)

    nova_viagem["ocorrencias"] = ocorrencias

    # Salvar no arquivo (sem with)
    file = open(arquivo_viagens, "a", encoding="utf-8")
    linha = f'{nova_viagem["nmr_voo"]};{nova_viagem["piloto"]};{nova_viagem["data_saida"]};{nova_viagem["hora_saida"]};{nova_viagem["data_chegada"]};{nova_viagem["hora_chegada"]};{",".join(nova_viagem["ocorrencias"])}\n'
    file.write(linha)
    file.close()

    lista_viagens.append(nova_viagem)

    print("\nViagem adicionada com sucesso!")

def modificar_viagem(lista_viagens, arquivo_viagens):
    print("Modificar Dados da Viagem\n")

    numero = get_numero("Número do voo: ")
    piloto = input("Nome do piloto: ")
    data_saida = get_data("Data da saída: ")
    hora_saida = get_hora("Hora da saída: ")

    encontrado = False
    for viagem in lista_viagens:
        if (viagem["nmr_voo"] == numero and
            viagem["piloto"].lower() == piloto.lower() and
            viagem["data_saida"] == data_saida and
            viagem["hora_saida"] == hora_saida):
            
            encontrado = True

            while True:
                barra_separacao()
                print(f"Número do Voo : {viagem['nmr_voo']}")
                print(f"Piloto : {viagem['piloto']}")
                print(f"Data Saída : {viagem['data_saida']}")
                print(f"Hora Saída : {viagem['hora_saida']}")
                print(f"Data Chegada : {viagem['data_chegada']}")
                print(f"Hora Chegada : {viagem['hora_chegada']}")
                print(f"Ocorrências : {' | '.join(viagem['ocorrencias'])}")
                barra_separacao()

                print("O que deseja modificar?")
                print("1 - Data Chegada")
                print("2 - Hora Chegada")
                print("3 - Ocorrências")
                print("4 - Sair")

                opcao = input("Digite a opção desejada: ")

                if opcao == "4":
                    break
                elif opcao == "1":
                    viagem["data_chegada"] = get_data("Nova data de chegada: ")
                elif opcao == "2":
                    viagem["hora_chegada"] = get_hora("Nova hora de chegada: ")
                elif opcao == "3":
                    novas_ocorrencias = []
                    while True:
                        ocorrencia = input("Digite nova ocorrência (-1 para terminar): ")
                        if ocorrencia == "-1":
                            break
                        novas_ocorrencias.append(ocorrencia)
                    viagem["ocorrencias"] = novas_ocorrencias
                else:
                    print("Opção inválida!")

    if not encontrado:
        print("Viagem não encontrada.")

    else:
    # Regravar todos os dados no arquivo (sem with)
        file = open(arquivo_viagens, "w", encoding="utf-8")
        for v in lista_viagens:
            linha = f'{v["nmr_voo"]};{v["piloto"]};{v["data_saida"]};{v["hora_saida"]};{v["data_chegada"]};{v["hora_chegada"]};{",".join(v["ocorrencias"])}\n'
            file.write(linha)
        file.close()
        
        print("Viagem modificada com sucesso.")

from fun import *

def excluir_viagem(lista_viagens, arquivo_viagens):
    print("Excluir Viagem")
    print("")

    numero = get_numero("Número do voo: ")
    piloto = input("Nome do piloto: ")
    data_saida = get_data("Data da saída: ")
    hora_saida = get_hora("Hora da saída: ")

    nova_lista = []
    excluida = False

    for viagem in lista_viagens:
        if (viagem["nmr_voo"] == numero and
            viagem["piloto"].lower() == piloto.lower() and
            viagem["data_saida"] == data_saida and
            viagem["hora_saida"] == hora_saida):

            excluida = True
        else:
            nova_lista.append(viagem)

    if excluida:
        file = open(arquivo_viagens, "w", encoding="utf-8")
        for v in nova_lista:
            linha = f'{v["nmr_voo"]};{v["piloto"]};{v["data_saida"]};{v["hora_saida"]};{v["data_chegada"]};{v["hora_chegada"]};{",".join(v["ocorrencias"])}\n'
            file.write(linha)
        file.close()

        print("Viagem excluída com sucesso.")

        lista_viagens = nova_lista.copy()
    else:
        print("Viagem não encontrada.")


def Viagens_SubMenu(viagens_lista, arquivo):
    opcao_submenu = 0
    while True:

        #Viagem = (Número do Voo, Piloto, Data da Saída, Hora Saída, Data da Chegada, HoraChegada, Ocorrências)
        #Chave = Número do Voo, Piloto, Data da Saída, Hora Saída
        #Multiplos = Ocorrências

        limpar_console()
        barra_separacao()
        print(f"1 - Listar todas Viagens")
        print(f"2 - Listar Viagem especifica")
        print(f"3 - Adicionar Viagem")
        print(f"4 - Modificar Viagem")
        print(f"5 - Excluir Viagem")
        print(f"6 - Sair")
        barra_separacao()

        print(f"\n")
        
        opcao_submenu = input("Digite a opção desejada:")

        if opcao_submenu == "6":
            break
        
        elif opcao_submenu == "1":

            limpar_console()
            barra_separacao()

            listar_viagens(viagens_lista, False)

            barra_separacao()

            input("Aperte Enter para continuar")
        elif opcao_submenu == "2":

            limpar_console()
            barra_separacao()

            listar_viagens(viagens_lista, True)

            barra_separacao()

            input("Aperte Enter para continuar")
        elif opcao_submenu == "3":
            limpar_console()
            barra_separacao()

            adicionar_viagem(viagens_lista, arquivo)

            barra_separacao()
            input("Aperte Enter para continuar")

        elif opcao_submenu == "4":
            limpar_console()
            barra_separacao()

            modificar_viagem(viagens_lista, arquivo)

            barra_separacao()
            input("Aperte Enter para continuar")

        elif opcao_submenu == "5":

            limpar_console()
            barra_separacao()

            excluir_viagem(viagens_lista, arquivo)

            barra_separacao()

            input("Aperte Enter para continuar")