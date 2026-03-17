
duracao = int(input())

horas, duracao = divmod(duracao, 3600)
minutos, duracao = divmod(duracao, 60)
segundos, duracao = divmod(duracao, 1)


print(f"{horas}:{minutos}:{segundos}")