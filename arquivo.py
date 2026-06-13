memorizacao = {}
def fibonacci(n) :
  if n in memorizacao :
    return memorizacao[n]

  if n == 0 :
    return n
  elif n == 1 :
    return n
  else :
    memorizacao[n] = fibonacci(n-1) + fibonacci(n-2)
    return memorizacao[n]

def imprimir(n) :
  if n < 0 :
    return 
  print(fibonacci(n), end= " ")
  imprimir(n-1)


num = int(input())
imprimir(num - 1)