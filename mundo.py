def mostrar_regioes(_personagem):

    print('==== MUNDO DE ELDORIA ====')

    regioes = {
        '1':{
            'nome':'Vila de Belmiro',
            'descricao':'Vila Belmiro é conhecida por seus grandes guerreiros como :Sôr Neymar e Lôr Pelé....',
            'perigo': 0
        },
        '2':{
            'nome':'Floresta Sombria',
            'descricao':'A Floresta Sombria é um lugar misterioso aonde existe criaturas perigosas....',
            'perigo': 2
        },
        '3':{
            'nome':'Montanhas de Ferro',
            'descricao':'As Montanhas de Ferro é conhecida por suas antigas minas abandoadas....',
            'perigo': 4    
        },
        '4':{
            'nome':'Terras Amaldiçoadas',
            'descricao':'As Terras Amaldiçoadas é um local desconhecido....',
            'perigo': 7
        },
    }
    while True:
        escolha = input(
            '1 - Vila de Belmiro\n'
            '2 - Floresta Sombria\n'
            '3 - Montanhas de Ferro\n'
            '4 - Terras Amaldiçoadas\n'
            '5 - Voltar\n'
            'Escolha uma Região:'
        )
        if escolha in regioes:
            regiao = regioes[escolha]
            print(f'Você escolheu a {regiao["nome"]}')
            print(regiao['descricao'])
            input('Pressione Enter para continuar...')
            break
        elif escolha == '5':
            print('Voltando ao menu do aventureiro...')
            break
        else:
            print('Opção inválida. Tente novamente!')
            continue

          
    return escolha


def comprar_na_loja(personagem):
    produtos = {
        '1': ('Poção de cura', 25, 'inventario'),
        '2': ('Espada de treino', 60, 'arma'),
        '3': ('Armadura de couro', 60, 'armadura'),
    }

    print('\n==== MERCADO DE BELMIRO ====')
    print(f'Seu ouro: {personagem["ouro"]}')
    print('1 - Poção de cura (25 ouro)')
    print('2 - Espada de treino (60 ouro): +3 ataque')
    print('3 - Armadura de couro (60 ouro): +3 defesa')
    print('4 - Voltar')

    escolha = input('Escolha um item: ')
    if escolha not in produtos:
        if escolha == '4':
            print('Voltando...')
        else:
            print('Opção inválida.')
        return

    nome, preco, tipo = produtos[escolha]
    if personagem['ouro'] < preco:
        print('Você não tem ouro suficiente.')
        return

    if tipo == 'inventario':
        personagem['ouro'] -= preco
        personagem['inventario'][nome] = personagem['inventario'].get(nome, 0) + 1
        print(f'Você comprou uma {nome}.')
    elif tipo == 'arma':
        if personagem['equipamentos']['arma'] == nome:
            print('Você já possui esta arma.')
            return
        personagem['ouro'] -= preco
        if personagem['equipamentos']['arma'] == 'Espada de treino':
            personagem['ataque'] -= 3
        personagem['equipamentos']['arma'] = nome
        personagem['ataque'] += 3
        print(f'Você equipou {nome}. (+3 ataque)')
    else:
        if personagem['equipamentos']['armadura'] == nome:
            print('Você já possui esta armadura.')
            return
        personagem['ouro'] -= preco
        if personagem['equipamentos']['armadura'] == 'Armadura de couro':
            personagem['defesa'] -= 3
        personagem['equipamentos']['armadura'] = nome
        personagem['defesa'] += 3
        print(f'Você equipou {nome}. (+3 defesa)')


