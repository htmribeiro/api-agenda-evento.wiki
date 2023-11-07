# Módulo 14 - Exercícios e Gabaritos

## Exercício 1

```html
<!>
<inicio>

Crie uma função que receba 2 números inteiros e faça a soma deles, retornando  
o resultado da soma.

</fim>
```

### Gabarito 1

```py
def somar_numero(numero_1, numero_2):
    soma = numero_1 + numero_2
    return soma


soma = somar_numero(2, 3)
print(f'A soma dos números é: {soma}')
```

## Exercício 2

```html
<!>
<inicio>

Crie uma função, que receba as dimensões de um terreno retangular  
(largura e comprimento) e mostre a área do terreno.

</fim>
```

### Gabarito 2

```py
def calcular_area_terreno(largura, comprimento):
    area = largura * comprimento
    return area


largura_input = input('Informe a largura: ')
comprimento_input = input('Informe o comprimento: ')

area = calcular_area_terreno(largura_input, comprimento_input)

print(f'O valor da área é de {area}m²')
```

## Exercício 3

```html
<!>
<inicio>

Crie uma função, que receba um texto qualquer com parâmetro e mostre uma  
mensagem como tamanho adaptável.

</fim>
```

### Gabarito 3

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

## Exercício 4

```html
<!>
<inicio>

</fim>
```

### Gabarito 4

```py

```

## Exercício 5

```html
<!>
<inicio>

</fim>
```

### Gabarito 5

```py

```

## Exercício 6

```html
<!>
<inicio>

</fim>
```

### Gabarito 6

```py

```

## Exercício 7

```html
<!>
<inicio>

</fim>
```

### Gabarito 7

```py

```

## Exercício 8

```html
<!>
<inicio>

</fim>
```

### Gabarito 8

```py

```

## Exercício 9

```html
<!>
<inicio>

</fim>
```

### Gabarito 9

```py

```
