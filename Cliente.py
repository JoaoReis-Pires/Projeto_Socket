import socket
import threading

HOST = input("Digite o IP do servidor [127.0.0.1]: ").strip()

if HOST == "":
    HOST = "127.0.0.1"

PORT = 5000


def receber_mensagens(cliente):
    """
    Fica recebendo mensagens do servidor.
    Essa função roda em uma thread separada.
    """
    while True:
        try:
            mensagem = cliente.recv(1024)

            if not mensagem:
                print("\nConexão encerrada pelo servidor.")
                break

            print(mensagem.decode("utf-8"), end="")

        except:
            break


def enviar_mensagens(cliente):
    """
    Lê mensagens digitadas pelo usuário e envia para o servidor.
    """
    while True:
        try:
            mensagem = input()

            cliente.sendall(mensagem.encode("utf-8"))

            if mensagem.lower() == "/sair":
                break

        except:
            break

    cliente.close()


def iniciar_cliente():
    """
    Cria o socket do cliente e conecta ao servidor.
    """
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        cliente.connect((HOST, PORT))
    except:
        print("Não foi possível conectar ao servidor.")
        return

    thread_receber = threading.Thread(
        target=receber_mensagens,
        args=(cliente,)
    )

    thread_receber.daemon = True
    thread_receber.start()

    enviar_mensagens(cliente)


if __name__ == "__main__":
    iniciar_cliente()