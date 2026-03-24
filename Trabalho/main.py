###METAS

##Menu inicial - Completo

##Banco_de_dados
#Carregar : Completo
#Salvar : Completo

##Pilotos - Menu: Completo
#Listar : Completo
#Listar_especifico : Completo
#Adicionar : Completo
#Modificar : Completo
#Excluir : Completo

##Viagens - Menu: Completo
#Listar : Completo
#Listar_especifico : Completo
#Adicionar : Completo
#Modificar : Completo
#Excluir : Completo

##Voos - Menu: Completo
#Listar : Completo
#Listar_especifico : Completo
#Adicionar : Completo
#Modificar : Completo
#Excluir : Completo

##Relatorios - Menu: Completo
#Completo

#Funções
from fun import *
import os

#Sub_Menus
from pilotos_submenu import Pilotos_SubMenu
from viagens_submenu import Viagens_SubMenu
from voos_submenu import Voos_SubMenu
from relatorios_submenu import Relatorios_SubMenu

#Variaveis iniciais

opcao = 0

pilotos_lista = []
voos_lista = []
viagens_lista = []

#Banco de dados

PASTA_DADOS = "Dados"
PILOTOS_DADOS = "pilotos_dados.txt"
VOOS_DADOS = "voos_dados.txt"
VIAGEM_DADOS = "viagens_dados.txt"

if not os.path.exists(PASTA_DADOS):
    os.makedirs(PASTA_DADOS)

if Existe_Arquivo(PILOTOS_DADOS, PASTA_DADOS):
    pilotos_lista = resgatar_dados_pilotos(os.path.join(PASTA_DADOS, PILOTOS_DADOS))

else:
    file = open(os.path.join(PASTA_DADOS, PILOTOS_DADOS), "w")
    file.write( #dados base só para ajudar o teste
        '1;Joao;10/10/1000;Masculino;Engenharia de pesca;email1@gmail.com,email2@gmail.com;(00)1111-1111,(00)2222-2222;\n'
        '2;Ana;15/05/1995;Feminino;Medicina;ana@email.com,ana.fernandes@email.com;(00)3333-3333,(00)4444-4444;\n'
        '3;Pedro;01/08/1987;Masculino;Arquitetura;pedro@outlook.com,pedro_silva@email.com;(00)5555-5555,(00)6666-6666;\n'
        '4;Mariana;20/12/1992;Feminino;Psicologia;mariana@gmail.com,mariana.oliveira@email.com;(00)7777-7777,(00)8888-8888;\n'
        '5;Lucas;11/09/2000;Masculino;Ciencia da Computacao;lucas.tech@email.com,lucas.silva@email.com;(00)9999-9999,(00)1010-1010;\n'
        '6;Gabriela;05/03/1985;Feminino;Engenharia Ambiental;gabriela@email.com,gabi123@email.com;(00)1212-1212,(00)2323-2323;\n'
    )
    file.close()

    pilotos_lista = resgatar_dados_pilotos(os.path.join(PASTA_DADOS, PILOTOS_DADOS))

if Existe_Arquivo(VOOS_DADOS, PASTA_DADOS):
    voos_lista = resgatar_dados_voos(os.path.join(PASTA_DADOS, VOOS_DADOS))
    
else:
    file = open(os.path.join(PASTA_DADOS, VOOS_DADOS), "w")
    file.write( #dados base só para ajudar o teste
        '1234;Fortaleza;Recife;800km;02:30;Boeing 737;Natal;\n'
        '5678;Sao Paulo;Rio de Janeiro;430km;01:10;Airbus A320;Campinas,Belo Horizonte;\n'
    )
    file.close()

    voos_lista = resgatar_dados_voos(os.path.join(PASTA_DADOS, VOOS_DADOS))

# Carregar dados de viagens
if Existe_Arquivo(VIAGEM_DADOS, PASTA_DADOS):
    viagens_lista = resgatar_dados_viagens(os.path.join(PASTA_DADOS, VIAGEM_DADOS))
else:
    file = open(os.path.join(PASTA_DADOS, VIAGEM_DADOS), "w")
    file.write( #dados base só para ajudar o teste
        '1234;Joao;01/01/2025;08:00;01/01/2025;10:30;Pouso suave, Clima bom;\n'
        '5678;Ana;02/01/2025;14:00;02/01/2025;15:10;Vento forte, Pequeno atraso;\n'
    )
    file.close()

    viagens_lista = resgatar_dados_viagens(os.path.join(PASTA_DADOS, VIAGEM_DADOS))

#Menu_Principal

while True:

    limpar_console()
    barra_separacao()
    print(f"1 - Submenu de Pilotos")
    print(f"2 - Submenu de Voos")
    print(f"3 - Submenu de Viagens")
    print(f"4 - Submenu Relatórios")
    print(f"5 - Sair")
    barra_separacao()

    print(f"\n")

    opcao = input("Digite a opção desejada:")

    if opcao == "5":
        break
    elif opcao == "1":
        Pilotos_SubMenu(pilotos_lista, os.path.join(PASTA_DADOS, PILOTOS_DADOS))
    elif opcao == "2":
        Voos_SubMenu(voos_lista, os.path.join(PASTA_DADOS, VOOS_DADOS))
    elif opcao == "3":
        Viagens_SubMenu(viagens_lista, os.path.join(PASTA_DADOS, VIAGEM_DADOS))
    elif opcao == "4":
        Relatorios_SubMenu(pilotos_lista, voos_lista, viagens_lista)

#O programa deverá utilizar Arquivos para a persistência dos dados manipulados pela aplicação.

#Em outras palavras, cada registro de Piloto, Voo e de cada Viagem deverá ser armazenado em
#um arquivo texto específico, que conterá apenas registros daquele mesmo tipo de entidade.

#O submenu Relatórios também deverá usar arquivos textos para a persistência dos relatórios gerados.