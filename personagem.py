import json
import os


ARQUIVO_SAVE = 'eldoria_save.json'


def criar_personagem():
    nome = input('Digite seu nome: ').strip()
    if not nome:
        nome = 'Aventureiro'

    while True:
        classe = input('Escolha uma classe (1- Guerreiro, 2- Mago, 3- Arqueiro): ')

        if classe == '1':
            classe = 'Guerreiro'
            hp = 120
            hp_maximo = 120
            mp = 30
            ataque = 15
            defesa = 12
            print(f'{nome} é um Guerreiro')
            break

        elif classe == '2':
            classe = 'Mago'
            hp = 70
            hp_maximo = 70
            mp = 120
            ataque = 20
            defesa = 5
            print(f'{nome} é um Mago')
            break
        elif classe == '3':
            classe = 'Arqueiro'
            hp = 90
            hp_maximo = 90
            mp = 60
            ataque = 17
            defesa = 8
            print(f'{nome} é um Arqueiro')
            break
        else:
            print('Classe inválida!')

    personagem = {
        'nome': nome,
        'classe': classe,
        'hp': hp,
        'hp_maximo': hp_maximo,
        'mp': mp,
        'ataque': ataque,
        'defesa': defesa,
        'nivel': 1,
        'xp': 0,
        'ouro': 50,
        'inventario': {
            'Poção de cura': 2,
            'Espada de treino': 0,
            'Armadura de couro': 0,
        },
        'equipamentos': {
            'arma': 'Nenhuma',
            'armadura': 'Nenhuma',
        },
        'missao': {
            'nome': 'Caçador de Lobos',
            'descricao': 'Derrote 3 Lobos Selvagens.',
            'progresso': 0,
            'objetivo': 3,
            'concluida': False,
            'recompensa_recebida': False,
        },
    }

    return personagem


def subir_nivel(personagem):
    xp_necessario = personagem['nivel'] * 100
    if personagem['xp'] < xp_necessario:
        return

    personagem['xp'] -= xp_necessario
    personagem['nivel'] += 1
    personagem['hp_maximo'] += 15
    personagem['mp'] += 10
    personagem['ataque'] += 3
    personagem['defesa'] += 2
    personagem['hp'] = personagem['hp_maximo']

    print(f'\nParabéns! {personagem["nome"]} chegou ao nível {personagem["nivel"]}!')
    print('HP, MP, ataque e defesa aumentaram.')


def usar_pocao(personagem):
    quantidade = personagem['inventario'].get('Poção de cura', 0)
    if quantidade <= 0:
        print('Você não possui Poções de cura.')
        return
    if personagem['hp'] >= personagem['hp_maximo']:
        print('Seu HP já está cheio.')
        return

    personagem['inventario']['Poção de cura'] -= 1
    personagem['hp'] = min(personagem['hp_maximo'], personagem['hp'] + 40)
    print(f'{personagem["nome"]} usou uma Poção de cura.')
    print(f'HP atual: {personagem["hp"]}/{personagem["hp_maximo"]}')


def salvar_jogo(personagem):
    caminho = os.path.join(os.getcwd(), ARQUIVO_SAVE)
    with open(caminho, 'w', encoding='utf-8') as arquivo:
        json.dump(personagem, arquivo, ensure_ascii=False, indent=4)
    print(f'Progresso salvo em {ARQUIVO_SAVE}.')


def carregar_jogo():
    caminho = os.path.join(os.getcwd(), ARQUIVO_SAVE)
    if not os.path.exists(caminho):
        return None

    with open(caminho, 'r', encoding='utf-8') as arquivo:
        personagem = json.load(arquivo)

    personagem.setdefault('hp_maximo', personagem['hp'])
    personagem.setdefault('ouro', 0)
    personagem.setdefault('inventario', {})
    personagem.setdefault('equipamentos', {'arma': 'Nenhuma', 'armadura': 'Nenhuma'})
    personagem.setdefault('missao', {
        'nome': 'Caçador de Lobos',
        'descricao': 'Derrote 3 Lobos Selvagens.',
        'progresso': 0,
        'objetivo': 3,
        'concluida': False,
        'recompensa_recebida': False,
    })
    return personagem