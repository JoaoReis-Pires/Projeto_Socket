import socket
import threading

HOST = "0.0.0.0"
PORT = 5000

clientes = []
nomes = {}

lock = threading.Lock()


def enviar_para_todos(mensagem, remetente=None):
    """
    Envia uma mensagem para todos os clientes conectados,
    menos para o cliente que enviou a mensagem.
    """
    with lock:
        lista_clientes = clientes.copy()

    for cliente in lista_clientes:
        if cliente != remetente:
            try:
                cliente.sendall(mensagem.encode("utf-8"))
            except:
                remover_cliente(cliente)


def remover_cliente(cliente):
    """
    Remove um cliente da lista de clientes conectados.
    """
    with lock:
        if cliente in clientes:
            clientes.remove(cliente)

        nome = nomes.pop(cliente, None)

    try:
        cliente.close()
    except:
        pass

    if nome:
        mensagem_saida = f"{nome} saiu do chat.\n"
        print(mensagem_saida, end="")
        enviar_para_todos(mensagem_saida)


def lidar_com_cliente(cliente, endereco):
    """
    Função executada para cada cliente conectado.
    Cada cliente fica em uma thread separada.
    """
    try:
        cliente.sendall("Digite seu nome: ".encode("utf-8"))
        nome = cliente.recv(1024).decode("utf-8").strip()

        if nome == "":
            nome = f"{endereco[0]}:{endereco[1]}"

        with lock:
            clientes.append(cliente)
            nomes[cliente] = nome

        print(f"{nome} conectou-se ao servidor.")

        cliente.sendall("Você entrou no chat. Digite /sair para encerrar.\n".encode("utf-8"))

        enviar_para_todos(f"{nome} entrou no chat.\n", cliente)

        while True:
            dados = cliente.recv(1024)

            if not dados:
                break

            mensagem = dados.decode("utf-8").strip()

            if mensagem.lower() == "/sair":
                break

            mensagem_formatada = f"{nome}: {mensagem}\n"
            print(mensagem_formatada, end="")

            enviar_para_todos(mensagem_formatada, cliente)

    except:
        pass
    finally:
        remover_cliente(cliente)


def iniciar_servidor():
    """
    Cria o socket do servidor e fica aguardando conexões.
    """
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    servidor.bind((HOST, PORT))

    servidor.listen()

    print(f"Servidor iniciado em {HOST}:{PORT}")
    print("Aguardando conexões...")

    while True:
        cliente, endereco = servidor.accept()

        thread = threading.Thread(
            target=lidar_com_cliente,
            args=(cliente, endereco)
        )

        thread.start()


if __name__ == "__main__":
    iniciar_servidor()