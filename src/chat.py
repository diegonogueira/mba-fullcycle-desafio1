from search import search_prompt


def main():
    print("Chat com PDF - Digite 'sair' para encerrar\n")

    while True:
        pergunta = input("Faça sua pergunta:\n\nPERGUNTA: ")

        if pergunta.strip().lower() == "sair":
            print("Encerrando chat. Até logo!")
            break

        resposta = search_prompt(pergunta)
        print(f"RESPOSTA: {resposta}\n")


if __name__ == "__main__":
    main()
