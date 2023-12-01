# 14.01 - Explicação Função

## Descrição

Função está vinculada a palavra rotina e rotina é algo que você faz constantemente.

### Algumas funções built-in do Python

* **input**
* **print**
* **range**
* **sqrt**
* **int**

### Exemplos de funções

#### Exemplo 1

Podemos escrever uma função que monta um cabeçalho sem a necessidade de ficar  
reescrevendo todas as vezes que for preciso utilizar um.

```py
def create_header():
    """Função para escrever cabeçalho"""
    print(10*'=')
    print('BEM-VINDO, Usuário!')
    print(10*'=')
```

* Por convenção de boas práticas o nome da função deve representar aquilo  
que ela faz.
* A primeira palavra deve ser um verbo. Por exemplo:
  > *pegar, criar, alterar...*

#### Exemplo 2

Uma função que escreve traços

```py
def write_strokes():
    print(10*'=')
```

#### Exemplo 3

* Podemos deixar a função do [exemplo 1](#exemplo-1), mais dinâmica, passando  
por parâmetro o nome que receberá as felicitações de boas vindas

    ```py
    def create_header(name):
        """Função para escrever cabeçalho"""
        print(10*'=')
        print(f'BEM-VINDO, {name}!')
        print(10*'=')
    ```

* colocando o nome em uma *variável e passá-la por parâmetro para a função*

    ```py
    create_header(name='Léo')
    ```

#### Escopo das Variáveis

* As variáveis criadas dentro do escopo da função poderão ser manipuladas dentro  
da função somente.
* Podemos ter variáveis com o mesmo nome dentro e fora do escopo da função,  
sem que uma interfira no valor da outra.

#### Exemplo 4

```py
number = 5

def write_number():
    number = 8
    print(number)

    # output: 8
```

* É possível passar qualquer quantidade de parâmetros para uma função, porém,  
a [PEP-8](https://github.com/htmribeiro/api-agenda-evento/wiki/explicacao-funcao#14-01-explicacao-funcao#o-que-e-pep-8) nos diz que devemos passar no máximo até 6 parâmetros

```py
def sum_numbers(value_a, value_b, value_c):
    print(value_a + value_b + value_c)
```

* Porém, se a função espera receber 3 argumentos e eu passar apenas 2, a  
chamada da função dará erro.

```py
def sum_numbers(value_a, value_b, value_c):
    print(value_a + value_b + value_c)

sum_numbers(value_a=9, value_b=1)

# Output -> ERROR
```

* Mas e se nem sempre eu tiver 3 valores para serem passados?
  * o python tem uma solução para isso, se chama:

#### Parâmetros Opcionais

Ou seja, podemos definir um valor padrão, que impedirá de causar erro.

  ```py
  def sum_numbers(value_a, value_b, value_c=0):
      print(value_a + value_b + value_c)

  sum_numbers(value_a=9, value_b=1)

  # Output -> 10
  ```

#### Retorno de função

Voltando ao exemplo da soma, se eu quisesse o resultado da soma para utilizar fora da função, num outro momento, por exemplo dar um `print()`?

* Podemos retornar o resultado da função e armazenar numa variável qualquer,  
por exemplo:

```py
value_c = sum_numbers(value_a=9, value_b=1)

print(value_c)
```

* Fazemos isso através do comando **`return`**:

  ```py
  def sum_numbers(value_a, value_b, value_c=0):
      result = value_a + value_b + value_c

      return result
  
  value_c = sum_numbers(value_a=9, value_b=1)

  print(value_c)

  # Output -> 10
  ```

* Sendo assim, para o escopo ***externo*** ter acesso ao valor de uma variável do  
escopo ***interno*** de uma função, precisamos do return da função.

### O que é [PEP-8][1]

São [documents][3] que tratam de novas funcionalidade e procedimentos para a linguagem python.

A [PEP-8][2] foi publicada em 2001 e escrita pelo *Guido van Rossum* e mais dois colegas

#### Referencias

* [Link da Aula][1]

---

**| [< PREV]() | [HOME](https://github.com/htmribeiro/api-agenda-evento/wiki/) | [UP](https://github.com/htmribeiro/api-agenda-evento/wiki/m14-Explica%C3%A7%C3%A3o-Fun%C3%A7%C3%A3o#1401---explica%C3%A7%C3%A3o-fun%C3%A7%C3%A3o) | [NEXT >](https://github.com/htmribeiro/api-agenda-evento/wiki/m14-Prepare-se-para-a-guerra#1402---prepare-se-para-a-guerra) |**

[](links)

[1]: https://dashboard.kiwify.com.br/course/354a4156-125f-4977-9af7-de014669a50c?lesson=dcabd055-f09f-4ee6-b974-51511453977e
[2]: <https://peps.python.org/pep-0008/>
[3]: <https://pep8.org/>
