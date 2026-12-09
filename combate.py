import random


from personagem import subir_nivel, usar_pocao


def criar_inimigo(perigo=0):
    if perigo >= 7:
        inimigos = [
            {'nome': 'Cavaleiro das Cinzas', 'hp': 120, 'ataque': 20, 'defesa': 10, 'Xp concedido': 80, 'ouro': 70},
            {'nome': 'Necromante Sombrio', 'hp': 95, 'ataque': 23, 'defesa': 7, 'Xp concedido': 90, 'ouro': 75},
        ]
    elif perigo >= 4:
        inimigos = [
            {'nome': 'Orc das Montanhas', 'hp': 80, 'ataque': 15, 'defesa': 6, 'Xp concedido': 50, 'ouro': 40},
            {'nome': 'Golem de Ferro', 'hp': 100, 'ataque': 12, 'defesa': 10, 'Xp concedido': 55, 'ouro': 45},
        ]
    elif perigo >= 2:
        inimigos = [
            {'nome': 'Lobo Selvagem', 'hp': 50, 'ataque': 8, 'defesa': 3, 'Xp concedido': 20, 'ouro': 15},
            {'nome': 'Aranha da Floresta', 'hp': 35, 'ataque': 11, 'defesa': 2, 'Xp concedido': 25, 'ouro': 18},
        ]
    else:
        inimigos = [
            {'nome': 'Rato Gigante', 'hp': 25, 'ataque': 5, 'defesa': 1, 'Xp concedido': 10, 'ouro': 8},
        ]

    return inimigos


def iniciar_encontro(perigo=0):
    inimigos = criar_inimigo(perigo)
    inimigo = random.choice(inimigos).copy()

    print('\n!!! UM INIMIGO APARECEU !!!')
    print(f'Você encontrou um {inimigo["nome"]}!')

    print('\n=== STATUS DO INIMIGO ===')
    print(f'HP: {inimigo["hp"]}')
    print(f'Ataque: {inimigo["ataque"]}')
    print(f'Defesa: {inimigo["defesa"]}')

    return inimigo

def atacar(personagem,inimigo):
    dano = max(1,personagem['ataque'] - inimigo['defesa'])
    inimigo['hp'] -= dano
    print(f'Você atacou o {inimigo["nome"]} e causou {dano} de dano!')
    print(f'HP restante do {inimigo["nome"]}: {inimigo["hp"]}')

def ataque_inimigo(personagem,inimigo):
    dano = max(1, inimigo['ataque'] - personagem['defesa'])
    personagem['hp'] -= dano
    print(f'O {inimigo["nome"]} atacou você e causou {dano} de dano!')
    print(f'HP restante: {personagem["hp"]}')

def iniciar_combate(personagem,inimigo):
    while personagem['hp'] > 0 and inimigo['hp'] > 0:
        print('\n=== SUA VEZ ===')
        print('1 - Atacar')
        print('2 - Defender')
        print('3 - Usar Poção')
        print('4 - Fugir')

        escolha = input('Escolha uma ação: ')

        if escolha == '1':
            atacar(personagem, inimigo)
            if inimigo['hp'] <= 0:
                print(f'Você derrotou o {inimigo["nome"]}!')
                personagem['xp'] += inimigo['Xp concedido']
                personagem['ouro'] += inimigo['ouro']
                print(f'Você ganhou {inimigo["Xp concedido"]} de XP!')
                print(f'Você ganhou {inimigo["ouro"]} de ouro!')
                atualizar_missao(personagem, inimigo)
                subir_nivel(personagem)
                break
            ataque_inimigo(personagem, inimigo)
            if personagem['hp'] <= 0:
                print('Você foi derrotado! Game Over.')
                break
        elif escolha == '2':
            dano = max(1, inimigo['ataque'] - personagem['defesa'])
            dano_defendido = max(1, dano // 2)
            personagem['hp'] -= dano_defendido
            print(f'Você levantou sua defesa e recebeu apenas {dano_defendido} de dano!')
            print(f'HP restante: {personagem["hp"]}')
            if personagem['hp'] <= 0:
                print('Você foi derrotado! Game Over.')
                break
        elif escolha == '3':
            usar_pocao(personagem)
            if personagem['hp'] > 0:
                ataque_inimigo(personagem, inimigo)
        elif escolha == '4':
            if random.choice([True, False]):
                print('Você conseguiu fugir!')
                break
            print('A fuga falhou!')
            ataque_inimigo(personagem, inimigo)
            if personagem['hp'] <= 0:
                print('Você foi derrotado! Game Over.')
                break
        else:
            print('Opção inválida. Tente novamente.')


def atualizar_missao(personagem, inimigo):
    missao = personagem['missao']
    if inimigo['nome'] != 'Lobo Selvagem' or missao['concluida']:
        return

    missao['progresso'] += 1
    print(f'Missão: {missao["progresso"]}/{missao["objetivo"]} Lobos derrotados.')

    if missao['progresso'] >= missao['objetivo']:
        missao['concluida'] = True
        if not missao['recompensa_recebida']:
            missao['recompensa_recebida'] = True
            personagem['ouro'] += 100
            personagem['xp'] += 50
            print('Missão concluída: Caçador de Lobos!')
            print('Recompensa: 100 ouro e 50 XP.')
            subir_nivel(personagem)
