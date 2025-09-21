def exibir_menu():
    print("13. Cadastrar item do menu")
    print("14. Atualizar item do menu")
    print("15. Consultar itens do menu")
    print("16. Criar pedido")
    print("17. Processar pedidos pendentes")
    print("18. Atualizar status de pedido")
    print("19. Cancelar pedido")
    print("20. Consultar pedidos")
    print("21. Filtrar pedidos por status")
    print("9. Cadastrar cliente")
    print("10. Criar novo pedido")
    print("11. Acompanhar pedidos")
    print("12. Relatório diário de vendas")
    print("\n====== FOODDELIVERY - GERENCIAMENTO DE PRODUTOS ======")
    print("1. Adicionar produto")
    print("2. Listar produtos")
    print("3. Remover produto")
    print("4. Buscar produto por nome")
    print("5. Editar produto")
    print("6. Salvar produtos em arquivo")
    print("7. Carregar produtos do arquivo")
    print("8. Sair")

def adicionar_item(lista_itens):
    nome = input("Nome do produto: ").strip()
    categoria = input("Categoria (ex: comida, bebida, remédio, mercado): ").strip()
    tipo = input("Tipo de estabelecimento (restaurante, bar, mercado, farmácia): ").strip()
    descricao = input("Descrição do produto: ").strip()
    disponibilidade = input("Disponível? (s/n): ").strip().lower() == 's'
    while True:
        preco = input("Preço (ex: 10.99): ").strip()
        try:
            preco_float = float(preco)
            break
        except ValueError:
            print("❗ Preço inválido. Digite um valor numérico.")

    item = {
        "nome": nome,
        "categoria": categoria,
        "tipo": tipo,
        "descricao": descricao,
        "disponibilidade": disponibilidade,
        "preco": preco_float
    }

    lista_itens.append(item)
    print(f"✅ Produto '{nome}' cadastrado com sucesso na FoodDelivery!")

def listar_itens(lista_itens):
    if not lista_itens:
        print("📭 Nenhum produto cadastrado.")
        return

    print("\n📋 Produtos cadastrados na FoodDelivery:")
    for i, item in enumerate(lista_itens, start=1):
        disp = "Disponível" if item.get('disponibilidade', True) else "Indisponível"
        print(f"{i}. Nome: {item['nome']} | Categoria: {item['categoria']} | Tipo: {item.get('tipo','')} | Preço: R$ {item['preco']:.2f} | {disp}\n   Descrição: {item.get('descricao','')} ")

def remover_item(lista_itens):
    nome = input("Digite o nome do produto a ser removido: ").strip()
    for item in lista_itens:
        if item['nome'].lower() == nome.lower():
            confirm = input(f"Tem certeza que deseja remover '{nome}' da FoodDelivery? (s/n): ").strip().lower()
            if confirm == 's':
                lista_itens.remove(item)
                print(f"🗑️ Produto '{nome}' removido com sucesso!")
            else:
                print("Remoção cancelada.")
            return
    print("❌ Produto não encontrado.")

def buscar_item(lista_itens):
    nome = input("Digite o nome do produto a buscar: ").strip()
    encontrados = [item for item in lista_itens if nome.lower() in item['nome'].lower()]

    if encontrados:
        print("\n🔍 Produtos encontrados:")
        for item in encontrados:
            disp = "Disponível" if item.get('disponibilidade', True) else "Indisponível"
            print(f"Nome: {item['nome']} | Categoria: {item['categoria']} | Tipo: {item.get('tipo','')} | Preço: R$ {item['preco']:.2f} | {disp}\nDescrição: {item.get('descricao','')}")
    else:
        print("❌ Nenhum produto encontrado com esse nome.")

def editar_item(lista_itens):
    nome = input("Digite o nome do produto a editar: ").strip()
    for item in lista_itens:
        if item['nome'].lower() == nome.lower():
            print(f"Editando '{item['nome']}' (deixe vazio para manter o valor atual)")
            novo_nome = input(f"Novo nome [{item['nome']}]: ").strip()
            nova_categoria = input(f"Nova categoria [{item['categoria']}]: ").strip()
            novo_tipo = input(f"Novo tipo de estabelecimento [{item.get('tipo','')}]: ").strip()
            nova_descricao = input(f"Nova descrição [{item.get('descricao','')}]: ").strip()
            nova_disp = input(f"Disponível? (s/n) [{ 's' if item.get('disponibilidade',True) else 'n' }]: ").strip().lower()
            novo_preco = input(f"Novo preço [{item['preco']:.2f}]: ").strip()
            if novo_nome:
                item['nome'] = novo_nome
            if nova_categoria:
                item['categoria'] = nova_categoria
            if novo_tipo:
                item['tipo'] = novo_tipo
            if nova_descricao:
                item['descricao'] = nova_descricao
            if nova_disp in ['s','n']:
                item['disponibilidade'] = (nova_disp == 's')
            if novo_preco:
                try:
                    item['preco'] = float(novo_preco)
                except ValueError:
                    print("❗ Preço inválido. Valor mantido.")
            print("✏️ Produto editado com sucesso!")
            return
    print("❌ Produto não encontrado.")

import json
def salvar_itens(lista_itens, arquivo="itens.json"):
    try:
        with open(arquivo, "w", encoding="utf-8") as f:
            json.dump(lista_itens, f, ensure_ascii=False, indent=2)
        print(f"💾 Produtos salvos em '{arquivo}'!")
    except Exception as e:
        print(f"Erro ao salvar: {e}")

def carregar_itens(arquivo="itens.json"):
    try:
        with open(arquivo, "r", encoding="utf-8") as f:
            lista = json.load(f)
        print(f"📂 Produtos carregados de '{arquivo}'!")
        return lista
    except FileNotFoundError:
        print(f"Arquivo '{arquivo}' não encontrado.")
    except Exception as e:
        print(f"Erro ao carregar: {e}")
    return []

def sistema_gerenciamento():
    lista_itens = []  # Itens do menu
    clientes = []
    pedidos = []  # Todos os pedidos
    itens_menu = []  # Estrutura de itens do menu
    codigo_item = 1
    fila_pendentes = []
    fila_aceitos = []
    fila_prontos = []

    print("Bem-vindo ao sistema FoodDelivery! Conectando restaurantes, bares, mercados e farmácias aos consumidores desde 2025.")
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (1-21): ").strip()

        if opcao == "1":
            adicionar_item(lista_itens)
        elif opcao == "2":
            listar_itens(lista_itens)
        elif opcao == "3":
            remover_item(lista_itens)
        elif opcao == "4":
            buscar_item(lista_itens)
        elif opcao == "5":
            editar_item(lista_itens)
        elif opcao == "6":
            salvar_itens(lista_itens)
        elif opcao == "7":
            lista_itens = carregar_itens()
        elif opcao == "8":
            print("👋 Saindo do sistema FoodDelivery. Até logo!")
            break
        elif opcao == "9":
            nome = input("Nome do cliente: ").strip()
            telefone = input("Telefone: ").strip()
            clientes.append({"nome": nome, "telefone": telefone})
            print(f"Cliente '{nome}' cadastrado!")
        elif opcao == "13":
            print("Cadastro de item do menu:")
            nome = input("Nome: ").strip()
            descricao = input("Descrição: ").strip()
            while True:
                preco = input("Preço: ").strip()
                try:
                    preco = float(preco)
                    break
                except:
                    print("Preço inválido.")
            while True:
                estoque = input("Estoque: ").strip()
                try:
                    estoque = int(estoque)
                    break
                except:
                    print("Estoque inválido.")
            item = {
                "codigo": codigo_item,
                "nome": nome,
                "descricao": descricao,
                "preco": preco,
                "estoque": estoque
            }
            itens_menu.append(item)
            codigo_item += 1
            print(f"Item '{nome}' cadastrado com código {item['codigo']}.")
        elif opcao == "14":
            print("Atualizar item do menu:")
            for i in itens_menu:
                print(f"Código: {i['codigo']} | Nome: {i['nome']} | Estoque: {i['estoque']}")
            cod = input("Digite o código do item para atualizar: ").strip()
            item = next((x for x in itens_menu if str(x['codigo']) == cod), None)
            if not item:
                print("Item não encontrado.")
                continue
            novo_nome = input(f"Novo nome [{item['nome']}]: ").strip()
            nova_desc = input(f"Nova descrição [{item['descricao']}]: ").strip()
            novo_preco = input(f"Novo preço [{item['preco']}]: ").strip()
            novo_estoque = input(f"Novo estoque [{item['estoque']}]: ").strip()
            if novo_nome:
                item['nome'] = novo_nome
            if nova_desc:
                item['descricao'] = nova_desc
            if novo_preco:
                try:
                    item['preco'] = float(novo_preco)
                except:
                    print("Preço inválido. Valor mantido.")
            if novo_estoque:
                try:
                    item['estoque'] = int(novo_estoque)
                except:
                    print("Estoque inválido. Valor mantido.")
            print("Item atualizado!")
        elif opcao == "15":
            print("Itens do menu:")
            for i in itens_menu:
                print(f"Código: {i['codigo']} | Nome: {i['nome']} | Descrição: {i['descricao']} | Preço: R$ {i['preco']:.2f} | Estoque: {i['estoque']}")
        elif opcao == "16":
            if not clientes:
                print("Cadastre um cliente antes de criar pedidos.")
                continue
            if not itens_menu:
                print("Cadastre itens no menu antes de criar pedidos.")
                continue
            print("Clientes:")
            for i, c in enumerate(clientes, 1):
                print(f"{i}. {c['nome']} - {c['telefone']}")
            idx_cliente = int(input("Selecione o cliente pelo número: ")) - 1
            cliente = clientes[idx_cliente]
            pedido_itens = []
            total = 0
            while True:
                print("Itens do menu:")
                for i in itens_menu:
                    print(f"Código: {i['codigo']} | Nome: {i['nome']} | Preço: R$ {i['preco']:.2f} | Estoque: {i['estoque']}")
                cod_item = input("Digite o código do item (ou ENTER para finalizar): ").strip()
                if not cod_item:
                    break
                item = next((x for x in itens_menu if str(x['codigo']) == cod_item), None)
                if not item:
                    print("Item não encontrado.")
                    continue
                qtd = input(f"Quantidade (estoque disponível: {item['estoque']}): ").strip()
                try:
                    qtd = int(qtd)
                except:
                    print("Quantidade inválida.")
                    continue
                if qtd > item['estoque'] or qtd <= 0:
                    print("Quantidade fora do estoque.")
                    continue
                pedido_itens.append({"item": item, "quantidade": qtd})
                total += item['preco'] * qtd
            if not pedido_itens:
                print("Pedido vazio.")
                continue
            cupom = input("Cupom de desconto (10% OFF se digitar 'FOOD10'): ").strip()
            if cupom == 'FOOD10':
                total *= 0.9
                print("Cupom aplicado!")
            pedido = {
                "cliente": cliente,
                "itens": pedido_itens,
                "status": "AGUARDANDO APROVACAO",
                "total": total
            }
            fila_pendentes.append(pedido)
            pedidos.append(pedido)
            print(f"Pedido criado para {cliente['nome']}! Total: R$ {pedido['total']:.2f} | Status: {pedido['status']}")
        elif opcao == "17":
            if not fila_pendentes:
                print("Nenhum pedido pendente.")
                continue
            pedido = fila_pendentes.pop(0)
            print(f"Processando pedido de {pedido['cliente']['nome']} | Total: R$ {pedido['total']:.2f}")
            acao = input("Aceitar (a) ou Rejeitar (r) pedido? ").strip().lower()
            if acao == 'a':
                pedido['status'] = "ACEITO"
                fila_aceitos.append(pedido)
                print("Pedido aceito!")
            elif acao == 'r':
                pedido['status'] = "REJEITADO"
                print("Pedido rejeitado!")
            else:
                print("Opção inválida. Pedido permanece pendente.")
        elif opcao == "18":
            print("Pedidos aceitos:")
            for i, p in enumerate(fila_aceitos, 1):
                print(f"{i}. Cliente: {p['cliente']['nome']} | Status: {p['status']}")
            idx = input("Selecione o pedido para atualizar status: ").strip()
            if not idx:
                continue
            pedido = fila_aceitos[int(idx)-1]
            print(f"Status atual: {pedido['status']}")
            print("1. FAZENDO\n2. FEITO\n3. ESPERANDO ENTREGADOR\n4. SAIU PARA ENTREGA\n5. ENTREGUE")
            novo_status = input("Novo status: ").strip()
            status_map = {"1": "FAZENDO", "2": "FEITO", "3": "ESPERANDO ENTREGADOR", "4": "SAIU PARA ENTREGA", "5": "ENTREGUE"}
            if novo_status in status_map:
                pedido['status'] = status_map[novo_status]
                if status_map[novo_status] == "FEITO":
                    fila_prontos.append(pedido)
                print("Status atualizado!")
            else:
                print("Opção inválida.")
        elif opcao == "19":
            print("Pedidos que podem ser cancelados:")
            for i, p in enumerate(pedidos, 1):
                if p['status'] in ["AGUARDANDO APROVACAO", "ACEITO"]:
                    print(f"{i}. Cliente: {p['cliente']['nome']} | Status: {p['status']}")
            idx = input("Selecione o pedido para cancelar: ").strip()
            if not idx:
                continue
            pedido = pedidos[int(idx)-1]
            if pedido['status'] in ["AGUARDANDO APROVACAO", "ACEITO"]:
                pedido['status'] = "CANCELADO"
                print("Pedido cancelado!")
            else:
                print("Não é possível cancelar este pedido.")
        elif opcao == "20":
            print("Todos os pedidos:")
            for i, p in enumerate(pedidos, 1):
                print(f"{i}. Cliente: {p['cliente']['nome']} | Total: R$ {p['total']:.2f} | Status: {p['status']}")
        elif opcao == "21":
            status_filtro = input("Digite o status para filtrar: ").strip().upper()
            print(f"Pedidos com status {status_filtro}:")
            for i, p in enumerate(pedidos, 1):
                if p['status'] == status_filtro:
                    print(f"{i}. Cliente: {p['cliente']['nome']} | Total: R$ {p['total']:.2f} | Status: {p['status']}")

# Inicia o sistema
sistema_gerenciamento()
