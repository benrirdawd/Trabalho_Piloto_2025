def listar_voos(voos_lista, especifico):

    voo_x = False
    flag_achado = False

    if len(voos_lista) == 0:
        print(f"Não há nenhum voo registrado!")
    else:
        if especifico == True:
            voo_x = get_numero("Número do Voo: ")
            limpar_console()

        for voo in voos_lista:
            if voo_x == voo["nmr_voo"] or voo_x == False:

                print("")

                print(f"Número : {voo['nmr_voo']}")
                print(f"Cidade Origem : {voo['cidade_origem']}")
                print(f"Cidade Destino : {voo['cidade_destino']}")
                print(f"Distância : {voo['distancia']}")
                print(f"Tempo Médio : {voo['tempo_medio']}")
                print(f"Aeronave : {voo['aeronave']}")

                escalas = ' | '.join(map(str, voo["Escalas"]))

                print(f"Escalas : {escalas}")

                flag_achado = True
        
        if flag_achado == False:
            print("Nenhum voo com esse registro foi encontrado")

def adicionar_voo(lista_voos, arquivo_voos):
    print("Adicionar Novo Voo\n")

    novo_voo = {}

    while True:
        numero = get_numero("Número do voo: ")

        if any(voo['nmr_voo'] == numero for voo in lista_voos):
            print("Número de voo já existente.\n")
        else:
            break

    novo_voo["nmr_voo"] = numero
    novo_voo["cidade_origem"] = input("Cidade de origem: ")
    novo_voo["cidade_destino"] = input("Cidade de destino: ")
    novo_voo["distancia"] = str(get_numero("Distância (km): "))+"km"
    novo_voo["tempo_medio"] = get_hora("Tempo médio: ")
    novo_voo["aeronave"] = input("Aeronave utilizada: ")

    escalas = []
    while True:
        escala = input("Digite uma escala (-1 para terminar): ")
        if escala == "-1":
            break
        else:
            escalas.append(escala)

    novo_voo["Escalas"] = escalas

    # Salvar no arquivo sem usar 'with'
    file = open(arquivo_voos, "a", encoding="utf-8")
    linha = f'{novo_voo["nmr_voo"]};{novo_voo["cidade_origem"]};{novo_voo["cidade_destino"]};{novo_voo["distancia"]};{novo_voo["tempo_medio"]};{novo_voo["aeronave"]};{",".join(novo_voo["Escalas"])}\n'
    file.write(linha)
    file.close()

    print("\nVoo adicionado com sucesso!")
    lista_voos.append(novo_voo)

def modificar_voo(lista_voos, arquivo_voos):
    print("Modificar Dados do Voo\n")

    numero = get_numero("Digite o número do voo que deseja modificar: ")

    encontrado = False
    for voo in lista_voos:
        if voo["nmr_voo"] == numero:
            encontrado = True

            while True:
                barra_separacao()
                print(f"Número : {voo['nmr_voo']}")
                print(f"Cidade Origem : {voo['cidade_origem']}")
                print(f"Cidade Destino : {voo['cidade_destino']}")
                print(f"Distância : {voo['distancia']}")
                print(f"Tempo Médio : {voo['tempo_medio']}")
                print(f"Aeronave : {voo['aeronave']}")
                print(f"Escalas : {' | '.join(voo['Escalas'])}")
                barra_separacao()

                print("O que deseja modificar?")
                print("1 - Cidade Origem")
                print("2 - Cidade Destino")
                print("3 - Distância")
                print("4 - Tempo Médio")
                print("5 - Aeronave")
                print("6 - Escalas")
                print("7 - Sair")

                opcao = input("Digite a opção desejada: ")

                if opcao == "7":
                    break
                elif opcao == "1":
                    voo["cidade_origem"] = input("Nova cidade de origem: ")
                elif opcao == "2":
                    voo["cidade_destino"] = input("Nova cidade de destino: ")
                elif opcao == "3":
                    voo["distancia"] = input("Nova distância (km): ")
                elif opcao == "4":
                    voo["tempo_medio"] = input("Novo tempo médio (ex: 3h20): ")
                elif opcao == "5":
                    voo["aeronave"] = input("Nova aeronave utilizada: ")
                elif opcao == "6":
                    novas_escalas = []
                    while True:
                        escala = input("Digite nova escala (-1 para terminar): ")
                        if escala == "-1":
                            break
                        novas_escalas.append(escala)
                    voo["Escalas"] = novas_escalas
                else:
                    print("Opção inválida!")

    if not encontrado:
        print("Voo não encontrado.")

    else:
        # Regravar todos os dados no arquivo sem 'with'
        file = open(arquivo_voos, "w", encoding="utf-8")
        for v in lista_voos:
            linha = f'{v["nmr_voo"]};{v["cidade_origem"]};{v["cidade_destino"]};{v["distancia"]};{v["tempo_medio"]};{v["aeronave"]};{",".join(v["Escalas"])}\n'
            file.write(linha)
        file.close()

        print("Voo modificado com sucesso.")

def excluir_voo(lista_voos, arquivo_voos):
    print("Excluir Voo")
    print("")

    numero = get_numero("Digite o número do voo que deseja excluir: ")

    flag_achado = False

    for i in range(len(lista_voos)):
        if lista_voos[i]["nmr_voo"] == numero:
            flag_achado = True

            print("\nVoo encontrado:")
            print(f"Número : {lista_voos[i]['nmr_voo']}")
            print(f"Cidade Origem : {lista_voos[i]['cidade_origem']}")
            print(f"Cidade Destino : {lista_voos[i]['cidade_destino']}")
            print(f"Distância : {lista_voos[i]['distancia']}")
            print(f"Tempo Médio : {lista_voos[i]['tempo_medio']}")
            print(f"Aeronave : {lista_voos[i]['aeronave']}")
            print(f"Escalas : {' | '.join(lista_voos[i]['Escalas'])}")

            confirmacao = input("Deseja realmente excluir este voo? (s/n): ").strip().lower()
            if confirmacao == "s":
                del lista_voos[i]
                print("")
                print("Voo excluído com sucesso!")

                # Regravar o arquivo com os voos restantes
                file = open(arquivo_voos, "w", encoding="utf-8")
                for v in lista_voos:
                    linha = f'{v["nmr_voo"]};{v["cidade_origem"]};{v["cidade_destino"]};{v["distancia"]};{v["tempo_medio"]};{v["aeronave"]};{",".join(v["Escalas"])}\n'
                    file.write(linha)
                file.close()

            else:
                print("")
                print("Operação cancelada.")

    if not flag_achado:
        print("Voo com esse número não foi encontrado.")

from fun import *

def Voos_SubMenu(voos_lista, arquivo):
    opcao_submenu = 0
    while True:

        #Voo = (Número, Cidade Origem, Cidade Destino, Distância, Tempo Médio, Aeronave, Escalas)
        #Chave = Número
        #Multiplos = Escalas
        
        limpar_console()
        barra_separacao()
        print(f"1 - Listar todos Voos")
        print(f"2 - Listar Voo especifico")
        print(f"3 - Adicionar Voo")
        print(f"4 - Modificar Voo")
        print(f"5 - Excluir Voo")
        print(f"6 - Sair")
        barra_separacao()

        print(f"\n")
        
        opcao_submenu = input("Digite a opção desejada:")

        if opcao_submenu == "6":
            break
        
        elif opcao_submenu == "1":

            limpar_console()
            barra_separacao()

            listar_voos(voos_lista, False)

            barra_separacao()

            input("Aperte Enter para continuar")
        elif opcao_submenu == "2":

            limpar_console()
            barra_separacao()

            listar_voos(voos_lista, True)

            barra_separacao()

            input("Aperte Enter para continuar")
        elif opcao_submenu == "3":

            limpar_console()
            barra_separacao()

            adicionar_voo(voos_lista, arquivo)

            barra_separacao()

            input("Aperte Enter para continuar")
        elif opcao_submenu == "4":

            limpar_console()
            barra_separacao()

            modificar_voo(voos_lista, arquivo)

            barra_separacao()

            input("Aperte Enter para continuar")
            
        elif opcao_submenu == "5":

            limpar_console()
            barra_separacao()

            excluir_voo(voos_lista, arquivo)

            barra_separacao()

            input("Aperte Enter para continuar")