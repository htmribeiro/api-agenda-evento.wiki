# função

def printar_tracinhos(texto=""):
    print('{:=^79}'.format(f'{texto}'))


printar_tracinhos("> Teste Aqui <")


def escrever_nome_formatado(nome):
    print(f'Meu nome é: {nome}')


escrever_nome_formatado('Hamilton')


def somar(numero_1, numero_2):
    print(numero_1 + numero_2)


somar(11, 32)


def saudar(nome, mensagem='Bom dia'):
    print(f'Olá, {nome}! {mensagem}.')


saudar('Hamilton')
saudar('Hamilton', 'Boa tarde')


def calcular_media(nota_1, nota_2):
    media_calculada = (nota_1 + nota_2) / 2
    return media_calculada


def verificar_se_aluno_aprovado(media):
    if media >= 7:
        print('Aluno APROVADO!')
    else:
        print('Aluno REPROVADO!')


media_do_aluno = calcular_media(9, 5)
verificar_se_aluno_aprovado(media_do_aluno)
