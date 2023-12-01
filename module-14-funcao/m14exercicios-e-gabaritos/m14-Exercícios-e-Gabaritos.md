# Módulo 14 - Exercícios e Gabaritos

## [Exercício 1][e1]

```html
<!>
<inicio>

Crie uma função que receba 2 números inteiros e faça a soma deles, retornando  
o resultado da soma.

</fim>
```

### [Gabarito 1][g1]

```py
def somar_numero(numero_1, numero_2):
    soma = numero_1 + numero_2
    return soma


soma = somar_numero(2, 3)
print(f'A soma dos números é: {soma}')
```

## [Exercício 2][e2]

```html
<!>
<inicio>

Crie uma função, que receba as dimensões de um terreno retangular  
(largura e comprimento) e mostre a área do terreno.

</fim>
```

### [Gabarito 2][g2]

```py
def calcular_area_terreno(largura, comprimento):
    area = largura * comprimento
    return area


largura_input = input('Informe a largura: ')
comprimento_input = input('Informe o comprimento: ')

area = calcular_area_terreno(largura_input, comprimento_input)

print(f'O valor da área é de {area}m²')
```

## [Exercício 3][e3]

```html
<!>
<inicio>

Crie uma função, que receba um texto qualquer com parâmetro e mostre uma  
mensagem como tamanho adaptável.

</fim>
```

### [Gabarito 3][g3]

```py
def printar_texto_adaptavel(texto):
    tamanho_texto = len(texto)
    print('-' * tamanho_texto)
    print(texto)
    print('-' * tamanho_texto)


printar_texto_adaptavel('Teste')
printar_texto_adaptavel('Curso Desenvolvedor Contratado')
printar_texto_adaptavel('Hamilton Ribeiro')
```

## [Exercício 4][e4]

```html
<!>
<inicio>

Crie uma função, que receba três parâmetros: início, fim e passo.  
Seu programa tem que realizar três contagens através da função criada:
- de 1 até 8, de 1 em 1
- de 8 até 0, de 2 em 2
- uma contagem "diferentona"

</fim>
```

### [Gabarito 4][g4]

```py
def contar(inicio, fim, passo):
    print(f'\nContagem de {incio} até {fim} de {passo} em {passo}: ', end='')

    if step < 0:
        stop -= 1
    else:
        stop += 1

    for indice in range(inicio, fim, passo):
        print(indice, end=' ')


contar(1, 8, 1)
contar(8, 0, -2)
contar(1, 20, 3)
```

## [Exercício 5][e5]

```html
<!>
<inicio>

Crie uma função, que vai receber como parâmetro o ano de nascimento de uma  
pessoa, retornando um valor literal indicando se uma pessoa tem voto NEGADO,  
OPCIONAL e OBRIGATÓRIO nas eleições.

</fim>
```

### [Gabarito 5][g5]

```py
from datetime import date


def verificar_idade_para_voto(ano_nascimento):
    ano_atual = date.today().year
    idade = ano_atual - ano_nascimento
    print(f'Você tem {idade} anos.', end=' ')

    if 18 <= idade <= 60:
        return 'Voto OBRIGATÓRIO'
        # Ou 
        # voto =  'Voto OBRIGATÓRIO'
    elif 16 <= idade < 18 or idade > 60:
        return 'Voto OPCIONAL'
        # Ou 
        # voto = 'Voto OPCIONAL'
    else:
        return 'Voto NEGADO'
        # Ou 
        # voto = 'Voto NEGADO'

    # return voto


ano_nascimento = int(input('Em que ano você nasceu? '))
voto = verificar_idade_para_voto(ano_nascimento)
print(voto)
```

## [Exercício 6][e6]

```html
<!>
<inicio>

Crie uma função que receba dois parâmetros: o primeiro será o número a  
calcular e o segundo um booleano, indicando se será mostrado ou não na tela o  
processo de cálculo do fatorial.

</fim>
```

### [Gabarito 6][g6]

```py
def calcular_fatorial(numero, visualizar_calculo=False):
    fatorial = 1

    print(f'\nO fatorial de {numero}! é: ', end='')

    for indice in range(numero, 0, -1):
        fatorial *= indice

        if visualizar_calculo is True:
            caracter = 'x'

            if indice == 1:
                caracter = '='
            print(f'{indice} {caracter}', end=' ')

    print(f'{fatorial}\n')


numero = int(input('Digite um número: '))
calcular_fatorial(numero, visualizar_calculo=True)
```

## [Exercício 7][e7]

```html
<!>
<inicio>

Crie uma função que pode receber uma lista de notas de alunos e vai retornar  
um dicionário com as seguintes informações:

- Quantidade de notas
- A maior nota
- A menor nota
- A média da turma
- A situação (opcional)

</fim>
```

### [Gabarito 7][g7]

```py
def exibir_media_aluno(lista_notas, situacao=False):
    quantidade_notas = len(lista_notas)
    maior_nota = max(lista_notas)
    menor_nota = min(lista_notas)
    media = sum(lista_notas) / quantidade_notas

    relatorio = {
        'quantidade_notas': quantidade_notas,
        'maior': maior_nota,
        'menor': menor_nota,
        'media': media
    }

    if situacao is True:
        if media >= 7:
            relatorio['situacao'] = 'APROVADO'
        else:
            relatorio['situacao'] = 'REPROVADO'

    return relatorio


# notas = [5, 10, 8, 6]
notas = [5, 3, 5, 6]
gerar_relatorio = exibir_media_aluno(notas, True)
print(gerar_relatorio)
```

## [Exercício 8][e8]

```html
<!>
<inicio>

Crie 4 funções. Uma para aumentar, outra para diminuir, outra para retornar o  
dobro e outra para a metade.

</fim>
```

### [Gabarito 8][g8]

```py
def aumentar(preco):
    aumento = preco + preco / 100 * 10
    return aumento


def diminuir(preco):
    desconto = preco - preco / 100 * 10
    return desconto


def dobrar(preco):
    dobro_preco = preco * 2
    return dobro_preco


def metade(preco):
    metade_preco = preco / 2
    return metade_preco


preco = float(input('Digite um preço: '))
aumento = aumentar(preco)
desconto = diminuir(preco)
dobro_preco = dobrar(preco)
metade_preco = metade(preco)

print(f'A metade de {preco} é {metade_preco}')
print(f'O dobro de {preco} é {dobro_preco}')
print(f'O preço com 10% de aumento é: {aumento}')
print(f'O preço com 10% de desconto é: {desconto}')
```

## [Exercício 9][e9]

```html
<!>
<inicio>

Modifique as funções que foram criadas no exercício anterior para que eles aceitem um parâmetro a mais, informando se o valor retornado por elas vai ser ou não formatado com o "R$".

</fim>
```

### [Gabarito 9][g9]

```py
def aumentar(preco, formatar=False):
    aumento = preco + preco / 100 * 10

    if formatar is True:
        return f'R$ {aumento}'

    return aumento


def diminuir(preco, formatar=False):
    desconto = preco - preco / 100 * 10
    return desconto


def dobrar(preco, formatar=False):
    dobro_preco = preco * 2
    return dobro_preco


def metade(preco, formatar=False):
    metade_preco = preco / 2
    return metade_preco


preco = float(input('Digite um preço: '))
aumento = aumentar(preco, formatar=True)
desconto = diminuir(preco, formatar=True)
dobro_preco = dobrar(preco, formatar=True)
metade_preco = metade(preco, formatar=True)

print(f'A metade de {preco} é {metade_preco}')
print(f'O dobro de {preco} é {dobro_preco}')
print(f'O preço com 10% de aumento é: {aumento}')
print(f'O preço com 10% de desconto é: {desconto}')
```

---

**| [< PREV](https://github.com/htmribeiro/api-agenda-evento/wiki/m14-Prepare-se-para-a-guerra#1402---prepare-se-para-a-guerra) | [HOME](https://github.com/htmribeiro/api-agenda-evento/wiki/) | [UP](https://github.com/htmribeiro/api-agenda-evento/wiki/m14-Exercicios-e-Gabaritos#m%C3%B3dulo-14---exerc%C3%ADcios-e-gabaritos) | [NEXT >](https://github.com/htmribeiro/api-agenda-evento/wiki/Introdu%C3%A7%C3%A3o-a-objeto#1501---introdu%C3%A7%C3%A3o-a-objetos) |**

[](links)

[e1]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=f562f89c-e292-4f15-a7b5-4eeafb34f7a9
[g1]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=b2e50d7f-e4cf-47ca-bdc0-a83a036368e7
[e2]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=c27b85c7-27a1-41a4-a8ff-9fd7865836aa
[g2]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=b6d94396-8bbe-4c4e-b44b-d57dc985b768
[e3]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=716078ca-3432-4695-af8f-f75e0842c892
[g3]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=090f324d-39a4-4d49-aacb-12dceb253b5d
[e4]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=6469e1d1-5924-4797-b983-e8466087f041
[g4]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=199632d0-ffa8-48f2-a1a6-e5dc9df9064f
[e5]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=e2aea47f-a9bc-4bbd-b5de-723e55f86547
[g5]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=2a96502c-6998-43b0-9c37-5fd8d2549c97
[e6]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=72d00006-ee6e-4853-b264-614f65259b8c
[g6]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=7908404f-468b-4122-849c-62e37922ecb7
[e7]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=5bdf3348-9650-4890-97cf-f9dff041cde3
[g7]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=784ed7d3-5522-4337-b3d3-2d22449fc34c
[e8]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=a9bb3ab1-59e3-4624-b133-82d43358a3e5
[g8]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=2822bef0-e435-4cbc-8f8b-83bc8cd266b0
[e9]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=84be6170-b298-4eac-a609-40a5cad43b33
[g9]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=03903070-eb88-4040-a51a-1353e65b0802
