from menu import mostrar_menu
from personagem import criar_personagem
from mundo import mostrar_regioes
from mundo import comprar_na_loja
from personagem import carregar_jogo, salvar_jogo, usar_pocao
from combate import iniciar_encontro, iniciar_combate
import random

def menu_aventureiro(personagem):
    
    while True:
        if personagem['hp'] <= 0:
            print('Seu personagem foi derrotado e não pode continuar a aventura.')
            return

        print(f'==== BEM-VINDO, {personagem["nome"]} ====')
        print('\n1- Explorar o mundo')
        print('2- Ver personagem')
        print('3- Inventário')
        print('4- Visitar loja')
        print('5- Ver missões')
        print('6- Salvar jogo')
        print('7- Voltar ao menu principal')

        opcao = input('Escolha uma opção: ')

        if opcao == '1':
            regiao = mostrar_regioes(personagem)

            if regiao != '5':
                perigos = {'1': 0, '2': 2, '3': 4, '4': 7}
                perigo = perigos[regiao]
                if random.random() < 0.25:
                    tesouro = random.choice(['Poção de cura', 'ouro'])
                    if tesouro == 'ouro':
                        quantidade = random.randint(10, 30)
                        personagem['ouro'] += quantidade
                        print(f'\nVocê encontrou um baú com {quantidade} de ouro!')
                    else:
                        personagem['inventario']['Poção de cura'] = personagem['inventario'].get('Poção de cura', 0) + 1
                        print('\nVocê encontrou uma Poção de cura em um baú!')

                inimigo = iniciar_encontro(perigo)
                iniciar_combate(personagem, inimigo)

        elif opcao == '2':
            print(f'nome:{personagem["nome"]}')
            print(f'classe:{personagem["classe"]}')
            print(f'nivel:{personagem["nivel"]}')
            print(f'xp:{personagem["xp"]}')
            print(f'hp:{personagem["hp"]}/{personagem["hp_maximo"]}')
            print(f'mp:{personagem["mp"]}')
            print(f'ataque:{personagem["ataque"]}')
            print(f'defesa:{personagem["defesa"]}')
            print(f'ouro:{personagem["ouro"]}')

        elif opcao == '3':
            print('\n==== INVENTÁRIO ====')
            print(f'Ouro: {personagem["ouro"]}')
            for item, quantidade in personagem['inventario'].items():
                print(f'- {item}: {quantidade}')
            print(f'Arma: {personagem["equipamentos"]["arma"]}')
            print(f'Armadura: {personagem["equipamentos"]["armadura"]}')
            usar = input('Deseja usar uma Poção de cura? (s/n): ').lower()
            if usar == 's':
                usar_pocao(personagem)

        elif opcao == '4':
            comprar_na_loja(personagem)

        elif opcao == '5':
            missao = personagem['missao']
            print('\n==== MISSÕES ====')
            print(f'{missao["nome"]}: {missao["descricao"]}')
            print(f'Progresso: {missao["progresso"]}/{missao["objetivo"]}')
            if missao['concluida']:
                print('Estado: Concluída')

        elif opcao == '6':
            salvar_jogo(personagem)

        elif opcao == '7':
            print('Voltando ao menu principal...')
            break

        else:
            print('Opção inválida.')

while True:
    escolha = mostrar_menu()

    if escolha == '1':
        print('Iniciando um novo jogo...')
        personagem = criar_personagem()
        menu_aventureiro(personagem)

    elif escolha == '2':
        personagem = carregar_jogo()
        if personagem is None:
            print('Não há um progresso salvo...')
        else:
            print(f'Progresso de {personagem["nome"]} carregado!')
            menu_aventureiro(personagem)

    elif escolha == '3':
        print('Créditos... Jogo desenvolvido por [Leandro Lobato]')
        print('Voltando ao menu principal...')

    elif escolha == '4':
        print('Saindo do jogo...')
        break

    else:
        print('Opção inválida. Tente novamente!')


