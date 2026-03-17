
idade_dias = int(input())

ano, idade_dias = divmod(idade_dias, 365)
meses, idade_dias = divmod(idade_dias, 30)
dias, idade_dias = divmod(idade_dias, 1)


print(f"{ano} ano(s)")
print(f"{meses} mes(es)")
print(f"{dias} dia(s)")