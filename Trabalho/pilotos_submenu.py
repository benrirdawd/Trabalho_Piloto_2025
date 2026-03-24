def listar_pilotos(lista_pilotos, especifico):

    piloto_x = False
    flag_achado = False

    if len(lista_pilotos) == 0:
        print(f"Não há nenhum piloto registrado!")
    else:
        if especifico == True:
            piloto_x = get_numero("Registro do piloto: ")

        for piloto in lista_pilotos:
            if piloto_x == int(piloto['registro']) or piloto_x == False:

                print("")

                print(f"Registro : {piloto['registro']}")
                print(f"Nome : {piloto['nome']}")
                print(f"Nascimento : {piloto['data_nasc']}")
                print(f"Sexo : {piloto['sexo']}")
                print(f"Especialização : {piloto['curso']}")

                emails = ' | '.join(map(str, piloto["emails"]))
                telefones = ' | '.join(map(str, piloto["telefones"]))
                
                print(f"E-mails: {emails}")
                print(f"Telefones: {telefones}")

                flag_achado = True
        
        if flag_achado == False:
            print("Nenhum piloto com esse registro foi encontrado")

def adicionar_piloto(lista_pilotos, arquivo_pilotos):
    print("Adicionar Novo Piloto")
    print("")

    novo_piloto = {}

    while True:

        registro = get_numero("Número do registro: ")

        flag_achado = False

        for piloto in lista_pilotos:
            if int(registro) == int(piloto['registro']):
                flag_achado = True
        
        if flag_achado == False:
            break
        else:
            print("Registro já existente")
            print("")
        
    novo_piloto["registro"] = registro
    novo_piloto["nome"] = input("Nome: ")
    novo_piloto["data_nasc"] = get_data("Data de nascimento: ")
    novo_piloto["sexo"] = input("Sexo: ")
    novo_piloto["curso"] = input("Curso de formação: ")

    emails = []
    while True:
        email = get_email("Digite o email (-1 para continuar):")
        if email == False:
            break
        else:
            emails.append(email)

    novo_piloto["emails"] = emails

    telefones = []
    while True:
        telefone = get_telefone("Digite o telefone (-1 para continuar):")
        if telefone == False:
            break
        else:
            telefones.append(telefone)

    novo_piloto["telefones"] = telefones

    emails = ','.join(map(str, emails))
    telefones = ','.join(map(str, telefones))

    # Salvar no arquivo
    file = open(arquivo_pilotos, "a")
    linha = f'{novo_piloto["registro"]};{novo_piloto["nome"]};{novo_piloto["data_nasc"]};{novo_piloto["sexo"]};{novo_piloto["curso"]};{emails};{telefones}\n'
    file.write(linha)
    file.close()

    lista_pilotos.append(novo_piloto)

    print("\nPiloto adicionado com sucesso!")

def modificar_piloto(lista_pilotos, arquivo_pilotos):
    print("Modificar Dados do Piloto")
    print("")

    registro = get_numero("Digite o número de registro do piloto que deseja modificar: ")

    encontrado = False
    for piloto in lista_pilotos:
        if int(piloto["registro"]) == int(registro):
            encontrado = True

            while True:
                barra_separacao()
                print(f"Registro : {piloto['registro']}")
                print(f"Nome : {piloto['nome']}")
                print(f"Nascimento : {piloto['data_nasc']}")
                print(f"Sexo : {piloto['sexo']}")
                print(f"Especialização : {piloto['curso']}")
                print(f"E-mails: {' | '.join(piloto['emails'])}")
                print(f"Telefones: {' | '.join(piloto['telefones'])}")
                barra_separacao()

                print("O que deseja modificar?")
                print("1 - Nome")
                print("2 - Nascimento")
                print("3 - Sexo")
                print("4 - Curso")
                print("5 - Emails")
                print("6 - Telefones")
                print("7 - Sair")
                opcao = input("Digite a opção desejada: ")

                if opcao == "7":
                    break
                elif opcao == "1":
                    piloto["nome"] = input("Novo nome: ")
                elif opcao == "2":
                    piloto["data_nasc"] = get_data("Nova data de nascimento: ")
                elif opcao == "3":
                    piloto["sexo"] = input("Novo sexo: ")
                elif opcao == "4":
                    piloto["curso"] = input("Novo curso: ")
                elif opcao == "5":
                    novos_emails = []
                    while True:
                        email = get_email("Digite o novo email (-1 para sair): ")
                        if email == False:
                            break
                        else:
                            novos_emails.append(email)
                    piloto["emails"] = novos_emails
                elif opcao == "6":
                    novos_telefones = []
                    while True:
                        telefone = get_telefone("Digite o novo telefone (-1 para sair): ")
                        if telefone == False:
                            break
                        else:
                            novos_telefones.append(telefone)
                    piloto["telefones"] = novos_telefones
                else:
                    print("Opção inválida!")

    if not encontrado:
        print("Registro não encontrado.")

    else:
        # Regravar todos os dados no arquivo
        file = open(arquivo_pilotos, "w")
        for p in lista_pilotos:
            linha = f'{p["registro"]};{p["nome"]};{p["data_nasc"]};{p["sexo"]};{p["curso"]};{",".join(p["emails"])};{",".join(p["telefones"])}\n'
            file.write(linha)
        print("Piloto modificado com sucesso.")

def excluir_piloto(lista_pilotos, arquivo_pilotos):
    print("Excluir Piloto")
    print("")

    registro = get_numero("Digite o número de registro do piloto que deseja excluir: ")

    flag_achado = False

    for i in range(len(lista_pilotos)):
        if int(lista_pilotos[i]["registro"]) == int(registro):
            flag_achado = True

            print("")
            print("Piloto encontrado:")
            print(f"Registro : {lista_pilotos[i]['registro']}")
            print(f"Nome : {lista_pilotos[i]['nome']}")
            print(f"Nascimento : {lista_pilotos[i]['data_nasc']}")
            print(f"Sexo : {lista_pilotos[i]['sexo']}")
            print(f"Especialização : {lista_pilotos[i]['curso']}")
            print(f"E-mails: {' | '.join(lista_pilotos[i]['emails'])}")
            print(f"Telefones: {' | '.join(lista_pilotos[i]['telefones'])}")

            confirmacao = input("Deseja realmente excluir este piloto? (s/n): ").strip().lower()
            if confirmacao == "s":
                del lista_pilotos[i]
                print("")
                print("Piloto excluído com sucesso!")

                # Regravar o arquivo com os pilotos restantes
                file = open(arquivo_pilotos, "w")
                for p in lista_pilotos:
                    linha = f'{p["registro"]};{p["nome"]};{p["data_nasc"]};{p["sexo"]};{p["curso"]};{",".join(p["emails"])};{",".join(p["telefones"])}\n'
                    file.write(linha)
                file.close()

            else:
                print("")
                print("Operação cancelada.")

    if not flag_achado:
        print("")
        print("Piloto com esse registro não foi encontrado.")


from fun import *

def Pilotos_SubMenu(pilotos_lista, arquivo):
    opcao_submenu = 0
    while True:

        #Piloto = (Registro do Piloto, Nome, Data de Nascimento, Sexo, Curso de Especialização, E-mails, Telefones)
        #Chave = Registro do Piloto
        #Multiplos = E-mails, Telefones

        limpar_console()
        barra_separacao()
        print(f"1 - Listar todos Pilotos")
        print(f"2 - Listar Piloto especifico")
        print(f"3 - Adicionar Piloto")
        print(f"4 - Modificar Piloto")
        print(f"5 - Excluir Piloto")
        print(f"6 - Sair")
        barra_separacao()

        print(f"\n")

        opcao_submenu = input("Digite a opção desejada:")

        if opcao_submenu == "6":
            break

        elif opcao_submenu == "1":

            limpar_console()
            barra_separacao()

            listar_pilotos(pilotos_lista, False)

            barra_separacao()

            input("Aperte Enter para continuar")
        elif opcao_submenu == "2":

            limpar_console()
            barra_separacao()

            listar_pilotos(pilotos_lista, True)

            barra_separacao()

            input("Aperte Enter para continuar")
        elif opcao_submenu == "3":

            limpar_console()
            barra_separacao()

            adicionar_piloto(pilotos_lista, arquivo)

            barra_separacao()

            input("Aperte Enter para continuar")
        elif opcao_submenu == "4":

            limpar_console()
            barra_separacao()

            modificar_piloto(pilotos_lista, arquivo)

            barra_separacao()

            input("Aperte Enter para continuar")

        elif opcao_submenu == "5":

            limpar_console()
            barra_separacao()

            excluir_piloto(pilotos_lista, arquivo)
            barra_separacao()

            input("Aperte Enter para continuar")