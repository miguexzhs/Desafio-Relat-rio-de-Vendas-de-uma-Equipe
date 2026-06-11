# Perguntas iniciais
num_vendedores = int(input("Quantidade de vendedores: "))
num_dias = int(input("Quantidade de dias: "))

# Variáveis para o resumo
total_equipe = 0.0
nome_melhor = ""
maior_total_vendedor = -1.0
maior_venda_dia = -1.0

# Repetição para cada vendedor
for i in range(num_vendedores):
    nome = input(f"\nNome do vendedor {i+1}: ")
    
    total_vendedor = 0.0
    folgas = 0
    
    # Repetição para cada dia daquele vendedor
    for dia in range(num_dias):
        venda = float(input(f"Venda no Dia {dia+1}: "))
        
        # if/else simples
        if venda < 0:
            # Se for negativo, não faz nada e ignora
            pass 
        else:
            if venda == 0:
                folgas = folgas + 1
            else:
                total_vendedor = total_vendedor + venda
                
                # Maior venda de um único dia
                if venda > maior_venda_dia:
                    maior_venda_dia = venda

    # Média do vendedor
    media = total_vendedor / num_dias
    
    # Soma total da equipe
    total_equipe = total_equipe + total_vendedor
    
    # Vendedor que mais vendeu na semana
    if total_vendedor > maior_total_vendedor:
        maior_total_vendedor = total_vendedor
        nome_melhor = nome

    # Resumo do vendedor
    print(f"-> Vendedor: {nome}")
    print(f"-> Total: R$ {total_vendedor:.2f}")  print(f"-> Média: R$ {media:.2f}")
    print(f"-> Folgas: {folgas} dia(s)")

# Resumo final
print(f"Total da equipe: R$ {total_equipe:.2f}")
print(f"Quem mais vendeu: {nome_melhor}")
print(f"Maior venda em um único dia: R$ {maior_venda_dia:.2f}")