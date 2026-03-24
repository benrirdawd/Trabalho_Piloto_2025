from fun import *
from datetime import datetime

def Relatorios_SubMenu(lista_pilotos, lista_voos, lista_viagens):
    while True:
        limpar_console()
        barra_separacao()
        print("Relatórios")
        barra_separacao()
        print("1 - Pilotos com mais de X anos de idade")
        print("2 - Voos com escalas em cidades específicas")
        print("3 - Viagens entre duas datas de saída")
        print("4 - Sair")
        barra_separacao()

        opcao = input("Digite a opção desejada: ")

        if opcao == "4":
            break

        elif opcao == "1":
            limpar_console()
            barra_separacao()
            x = get_numero("Mostrar pilotos com mais de quantos anos? ")
            barra_separacao()
            for piloto in lista_pilotos:
                idade = calcular_idade(piloto["data_nasc"])
                if idade > x:
                    print(f"\nRegistro : {piloto['registro']}")
                    print(f"Nome : {piloto['nome']}")
                    print(f"Data de nascimento : {piloto['data_nasc']} (Idade: {idade})")
                    print(f"Sexo : {piloto['sexo']}")
                    print(f"Curso : {piloto['curso']}")
                    print(f"E-mails : {' | '.join(piloto['emails'])}")
                    print(f"Telefones : {' | '.join(piloto['telefones'])}")
            print("")
            input("Aperte Enter para continuar")

        elif opcao == "2":
            limpar_console()
            barra_separacao()

            cidades = []
            while True:
                cidade = input("Digite o nome da cidade (-1 para continuar): ")
                if cidade == "-1":
                    break
                else:
                    cidades.append(cidade)

            barra_separacao()
            for voo in lista_voos:
                escalas = voo["Escalas"]
                cidades_encontradas = 0

                for i in range(len(cidades)):
                    encontrada = False
                    for j in range(len(escalas)):
                        if cidades[i].strip().lower() == escalas[j].strip().lower():
                            encontrada = True
                            break
                    if encontrada:
                        cidades_encontradas += 1
                    else:
                        break  # Se uma cidade não for encontrada, não precisa continuar

                if cidades_encontradas == len(cidades):
                    print(f"\nNúmero : {voo['nmr_voo']}")
                    print(f"Cidade Origem : {voo['cidade_origem']}")
                    print(f"Cidade Destino : {voo['cidade_destino']}")
                    print(f"Distância : {voo['distancia']}")
                    print(f"Tempo Médio : {voo['tempo_medio']}")
                    print(f"Aeronave : {voo['aeronave']}")
                    print(f"Escalas : {' | '.join(voo['Escalas'])}")

            print("")
            input("Aperte Enter para continuar")


        elif opcao == "3":
            limpar_console()
            barra_separacao()
            data_inicio = get_data("Data de início: ")
            data_fim = get_data("Data de fim: ")
            barra_separacao()

            for viagem in lista_viagens:
                data_saida_viagem = datetime.strptime(viagem["data_saida"], "%d/%m/%Y")
                data_inicio_dt = datetime.strptime(data_inicio, "%d/%m/%Y")
                data_fim_dt = datetime.strptime(data_fim, "%d/%m/%Y")

                if data_inicio_dt <= data_saida_viagem <= data_fim_dt:
                    print(f"\nNúmero do Voo : {viagem['nmr_voo']}")
                    print(f"Piloto : {viagem['piloto']}")
                    print(f"Data Saída : {viagem['data_saida']}  Hora Saída: {viagem['hora_saida']}")
                    print(f"Data Chegada : {viagem['data_chegada']}  Hora Chegada: {viagem['hora_chegada']}")
                    print(f"Ocorrências : {' | '.join(viagem['ocorrencias'])}")

                    # Buscar nome e dados extras do piloto
                    piloto = next((p for p in lista_pilotos if p["nome"].lower() == viagem["piloto"].lower()), None)
                    if piloto:
                        print(f"Registro do piloto : {piloto['registro']}")

                    # Buscar dados extras do voo
                    voo = next((v for v in lista_voos if v["nmr_voo"] == viagem["nmr_voo"]), None)
                    if voo:
                        print(f"Cidade Origem : {voo['cidade_origem']}")
                        print(f"Cidade Destino : {voo['cidade_destino']}")

            print("")
            input("Aperte Enter para continuar")

        else:
            print("Opção inválida!")
            input("Aperte Enter para continuar")