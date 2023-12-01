# 14.02 - Prepare-se para a Guerra

## Definição

Neste módulo estamos falando sobre função, e o que é função?
É uma forma de separar parte de um código, dentro de um código maior

### Estrutura

* Uma função, no python, é inicia pela palavra reservada **`def`**
* seguida pelo seu **`nome`** que precede os parenteses **`( )`**
  > O nome da função deverá expressar a responsabilidade que ela executará.
* e para finalizar a estrutura da função com os dois-pontos **`:`**
* A seguir, tudo o que estiver abaixo e indentado à direita, fará parte do  
escopo dessa função.

#### Exemplo 1 - Função sem parâmetro

```py
def printar_tracinhos():
    print('{:=^79}'.format(''))
```

### Invocando/chamando uma função

Para utilizar a função criada, basta que você a chame/invoque pelo seu nome  
juntamente com os parenteses.

```py
printar_tracinhos()
```

* A Função **deve** ser chamada após a criação da mesma, nunca antes.  
Ou seja, não é possível chamar algo que até o momento da chamada ainda não exista.

---

#### Exemplo 2 - Função com 1 parâmetro

```py
def printar_tracinhos(texto=""):
    print('{:=^79}'.format(f'{texto}'))


printar_tracinhos("> Teste Aqui <")


def escrever_nome_formatado(nome):
    print(f'Meu nome é: {nome}')


escrever_nome_formatado('Hamilton')
```

#### Exemplo 3 - Função com dois ou mais parâmetros

```py
def somar(numero_1, numero_2):
    print(numero_1 + numero_2)


somar(8, 16)
```

#### Exemplo 4 - Função com parâmetro *default* (padrão)

```py
def printar_tracinhos(texto=""):
    print('{:=^79}'.format(f'{texto}'))


printar_tracinhos("> Teste Aqui <")


def saudar(nome, mensagem='Bom dia'):
    print(f'Olá, {nome}! {mensagem}.')


saudar('Hamilton')
saudar('Hamilton', 'Boa tarde')
```

Até aqui vimos como passamos um valor *"de fora"* para dentro de uma função,  
agora vamos ver um exemplo de como passar um valor *"de dentro"* para fora de  
uma função, utilizando a palavra reservada **`return`**.

#### Exemplo 5 - Função com `return`

```py
def calcular_media(nota_1, nota_2):
    media_calculada = (nota_1 + nota_2) / 2
    return media_calculada


def verificar_se_aluno_aprovado(media):
    if media >= 7:
        print('Aluno APROVADO!')
    else:
        print('Aluno REPROVADO!')


media_do_aluno = calcular_media(9, 4)
verificar_se_aluno_aprovado(media_do_aluno)
```

#### Referencias

* [Link da Aula][1]

---

**| [< PREV](https://github.com/htmribeiro/api-agenda-evento/wiki/m14-Explica%C3%A7%C3%A3o-Fun%C3%A7%C3%A3o#1401---explica%C3%A7%C3%A3o-fun%C3%A7%C3%A3o) | [HOME](https://github.com/htmribeiro/api-agenda-evento/wiki/) | [UP](https://github.com/htmribeiro/api-agenda-evento/wiki/m14-Prepare-se-para-a-guerra#1402---prepare-se-para-a-guerra) | [NEXT >](https://github.com/htmribeiro/api-agenda-evento/wiki/m14-Exerc%C3%ADcios-e-Gabaritos#m%C3%B3dulo-14--exerc%C3%ADcios-e-gabaritos) |**

[](links)

[1]: <https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=1115db5b-fbd4-4d3e-8ac9-428513fe4225>
