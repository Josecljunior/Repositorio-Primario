print ("Hello, World!")

from datetime import date

nome = input ("Digite seu nome: ")

ano_nascimento = int (input ("Insira o ano de nascimento: "))
mes_nascimento = int (input ("Insira o mes: "))
dia_nascimento = int (input ("Insira o dia: "))

def idade_real(ano_nascimento,mes_nascimento,dia_nascimento):
    ano_atual= date.today().year
    mes_atual= date.today().month
    dia_atual= date.today().day

    idade = ano_atual - ano_nascimento
    
    if mes_atual < mes_nascimento or (mes_atual == mes_nascimento and dia_atual < dia_nascimento):
            idade = idade - 1
            return idade   

idade = idade_real(ano_nascimento, dia_nascimento, mes_nascimento)


print (f"então você se chama {nome} e tem {idade} anos, certo?")
