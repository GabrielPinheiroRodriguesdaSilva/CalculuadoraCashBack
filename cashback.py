def calcular_cashback(valor, desconto, tipo_cliente):


    valor_final = valor * (1 - desconto / 100)

   
    cashback = valor_final * 0.05

  
    if tipo_cliente == "vip":
        cashback *= 1.10

    
    if valor_final > 500:
        cashback *= 2

    return round(valor_final, 2), round(cashback, 2)


print("=== CALCULADORA DE CASHBACK ===")



while True:
    tipo = input("Você é VIP ou Normal? ").strip().lower()
    
    if tipo == "vip" or tipo == "normal":
        break
    else:
        print("Tipo inválido, tente novamente.")



while True:
    try:
        valor = float(input("Digite o valor da compra: R$ "))
        break
    except:
        print("Valor inválido, digite apenas números.")



while True:
    print("\nEscolha o desconto:")
    print("1 - 10%")
    print("2 - 15%")
    print("3 - 20%")
    print("4 - Sem Desconto")
    

    opcao = input("Digite a opção: ").strip()

    if opcao == "1":
        desconto = 10
        break
    elif opcao == "2":
        desconto = 15
        break
    elif opcao == "3":
        desconto = 20
        break
    elif opcao == "4":
        desconto = 0
        break
    else:
        print("Opção inválida, tente novamente.")


valor_final, cashback = calcular_cashback(valor, desconto, tipo)

print("\n===== RESULTADO =====")
print(f"Tipo Cliente: {tipo.upper()}")
print(f"Desconto: {desconto}%")
print(f"Valor Final: R$ {valor_final}")
print(f"Cashback: R$ {cashback}")