from agent import classify_intent, generate_cypher, execute_query


def run_chatbot():

    print("Knowledge Graph Chatbot Started (type 'exit' to quit)")

    while True:

        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        intent = classify_intent(user_input)

        cypher = generate_cypher(user_input)

        result = execute_query(cypher)

        print("Bot:", result)


if __name__ == "__main__":
    run_chatbot()