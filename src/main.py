from src.service import (
    VALID_PRIORITIES, VALID_STATUSES, build_report, create_request,
    list_requests, search_requests, update_status,
)


def show_requests(items):
    if not items:
        print("\nNenhuma solicitação encontrada.")
        return
    print("\nID | Título | Solicitante | Prioridade | Status")
    print("-" * 76)
    for item in items:
        print(
            f'{item["id"]} | {item["title"]} | {item["requester"]} | '
            f'{item["priority"]} | {item["status"]}'
        )


def main():
    while True:
        print("""
=== FlowDesk | Gestão de Solicitações ===
1. Cadastrar solicitação
2. Listar solicitações
3. Buscar solicitação
4. Atualizar status
5. Exibir relatório
0. Sair
""")
        option = input("Escolha: ").strip()

        try:
            if option == "1":
                title = input("Título: ")
                description = input("Descrição: ")
                requester = input("Solicitante: ")
                print("Prioridades:", ", ".join(sorted(VALID_PRIORITIES)))
                priority = input("Prioridade [Média]: ").strip() or "Média"
                request_id = create_request(title, description, requester, priority)
                print(f"Solicitação cadastrada com ID {request_id}.")
            elif option == "2":
                show_requests(list_requests())
            elif option == "3":
                term = input("Termo para busca: ")
                show_requests(search_requests(term))
            elif option == "4":
                request_id = int(input("ID da solicitação: "))
                print("Status:", ", ".join(sorted(VALID_STATUSES)))
                status = input("Novo status: ")
                if update_status(request_id, status):
                    print("Status atualizado.")
                else:
                    print("ID não encontrado.")
            elif option == "5":
                report = build_report()
                print(f'\nTotal de solicitações: {report["total"]}')
                print("Por status:", report["by_status"] or "Sem dados")
                print("Por prioridade:", report["by_priority"] or "Sem dados")
            elif option == "0":
                print("Até mais!")
                break
            else:
                print("Opção inválida.")
        except (ValueError, TypeError) as error:
            print(f"Não foi possível concluir: {error}")


if __name__ == "__main__":
    main()
