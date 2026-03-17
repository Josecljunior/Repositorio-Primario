
valor_decomposto = float(input())

valor_decomposto = int(round(valor_decomposto * 100))

n100, valor_decomposto = divmod(valor_decomposto, 10000)

n050, valor_decomposto = divmod(valor_decomposto, 5000) 

n020, valor_decomposto = divmod(valor_decomposto, 2000)

n010, valor_decomposto = divmod(valor_decomposto, 1000)

n005, valor_decomposto = divmod(valor_decomposto, 500)

n002, valor_decomposto = divmod(valor_decomposto, 200) 

m1, valor_decomposto = divmod(valor_decomposto, 100)

m05, valor_decomposto = divmod(valor_decomposto, 50)

m025, valor_decomposto = divmod(valor_decomposto, 25)

m010, valor_decomposto = divmod(valor_decomposto, 10)

m005, valor_decomposto = divmod(valor_decomposto, 5)

m001, valor_decomposto = divmod(valor_decomposto, 1)

print("NOTAS:")
print(f"{n100} nota(s) de R$ 100.00")
print(f"{n050} nota(s) de R$ 50.00")
print(f"{n020} nota(s) de R$ 20.00")
print(f"{n010} nota(s) de R$ 10.00")
print(f"{n005} nota(s) de R$ 5.00")
print(f"{n002} nota(s) de R$ 2.00")
print("MOEDAS:")
print(f"{m1} moeda(s) de R$ 1.00")
print(f"{m05} moeda(s) de R$ 0.50")
print(f"{m025} moeda(s) de R$ 0.25")
print(f"{m010} moeda(s) de R$ 0.10")
print(f"{m005} moeda(s) de R$ 0.05")
print(f"{m001} moeda(s) de R$ 0.01")