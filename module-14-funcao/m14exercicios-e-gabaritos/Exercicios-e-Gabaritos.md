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

</fim>
```

### [Gabarito 6][g6]

```py

```

## [Exercício 7][e7]

```html
<!>
<inicio>

</fim>
```

### [Gabarito 7][g7]

```py

```

## [Exercício 8][e8]

```html
<!>
<inicio>

</fim>
```

### [Gabarito 8][g8]

```py

```

## [Exercício 9][e9]

```html
<!>
<inicio>

</fim>
```

### [Gabarito 9][g9]

```py

```

---

**| [< PREV](https://github.com/htmribeiro/api-agenda-evento/wiki/Prepare-se-para-a-guerra#1402---prepare-se-para-a-guerra) | [HOME](https://github.com/htmribeiro/api-agenda-evento/wiki/) | [UP](https://github.com/htmribeiro/api-agenda-evento/wiki/Exercicios-e-Gabaritos#m%C3%B3dulo-14---exerc%C3%ADcios-e-gabaritos) | [NEXT >]() |**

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
[e6]: 
[g6]: 
[e7]: 
[g7]: 
[e8]: 
[g8]: 
[e9]: 
[g9]: 
