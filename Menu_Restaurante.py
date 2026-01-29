# MENU DE RESTAURANTE

# Função para exibir o menu na tela
def exibir_menu():
    print("\n=== Seja bem-vindo ao restaurante GitFood ===")
    print(50 * "-")
    print("1 - Git Burguer (Hambúrguer) - R$ 25,00")    #Opção 1
    print("2 - Pizza - R$ 40,00")                       #Opção 2
    print("3 - Barca de Sushi - R$ 50,00")              #Opção 3
    print("4 - Parmegiana - R$ 35,00")                  #Opção 4
    print("5 - Batata frita - R$ 15,00")                #Opção 5
    print("6 - Refrigerante lata - R$ 6,00")            #Opção 6
    print("0 - Sair")

# Variável para acumular o valor total do pedido
total = 0


# Loop infinito (só para quando o usuário escolher sair)
while True:
    exibir_menu()
    opcao = input("Digite sua opção: ")

    # Escolha do prato
    match opcao:
        case "1":
            print("Você escolheu o Git Burguer - R$ 25,00")
            total += 25
        case "2":
            print("Você escolheu a Pizza - R$ 40,00")
            total += 40
        case "3":
            print("Você escolheu o Sushi - R$ 50,00")
            total += 50
        case "4":
            print("Você escolheu a Parmegiana - R$ 35,00")
            total += 35
        case "5":
            print("Você escolheu Batata frita - R$ 15,00")
            total += 15
        case "6":
            print("Você escolheu Refrigerante lata - R$ 6,00")
            total += 6
        case "0":
            print("Obrigado pela visita ao GitFood! Volte sempre")
            break
        case _:
            print("Opção inválida, tente novamente.")
            continue  # volta pro menu

    # Criando carrinho de compras (Pergunta se o cliente quer continuar pedindo)
    continuar = input("Deseja continuar pedindo? (s/n): ").lower()

    if continuar == "s":
        continue  # volta pro menu para pedir mais
    else:
        # Mostra o valor total e as opções de pagamento
        print(f"\nValor total do pedido: R$ {total},00")
        print("\nFormas de pagamento:")
        print("1 - Dinheiro")
        print("2 - Cartão de crédito")
        print("3 - Pix")
        pagamento = input("Escolha a forma de pagamento: ")


        match pagamento:
            case "1":
                print(f"Pagamento em Dinheiro confirmado! Total: R$ {total},00")
            case "2":
                print(f"Pagamento no Cartão de crédito confirmado! Total: R$ {total},00")
            case "3":
                print(f"Pagamento via Pix confirmado! Total: R$ {total},00")
                print("Chave Pix para pagamento: gitfood@gmail.com")
            case _:
                print("Forma de pagamento inválida.")

        print("\nPedido finalizado. Obrigado pela preferência!")
        break
