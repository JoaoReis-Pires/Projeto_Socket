# Chat via Terminal com Sockets em Python

## Resumo do Projeto

Este projeto implementa um sistema simples de comunicação em rede na forma de um chat via terminal. Utilizando a linguagem Python e a arquitetura cliente-servidor, a aplicação permite que múltiplos usuários se conectem simultaneamente e troquem mensagens em tempo real.

A comunicação foi construída sobre o protocolo **TCP**, escolhido especificamente por garantir uma conexão segura e assegurar que as mensagens sejam entregues na ordem exata em que foram enviadas.

## Como Funciona

* **Servidor (`src/Servidor.py`):** Atua como o ponto central. Ele escuta as conexões, identifica os usuários e utiliza *threads* para gerenciar vários clientes ao mesmo tempo, repassando as mensagens para todos no chat.
* **Cliente (`src/Cliente.py`):** Conecta-se ao servidor informando o IP (pode ser o local `127.0.0.1`) e um nome de usuário. Também utiliza *threads* para conseguir enviar e receber mensagens de forma simultânea.

## Como Executar

1. Certifique-se de ter **Python** instalado em sua máquina.
2. Abra um terminal na pasta do projeto e inicie o servidor:

   ```bash
   python src/Servidor.py
   ```

3. Abra um **novo terminal** na mesma pasta e inicie um cliente:

   ```bash
   python src/Cliente.py
   ```

4. Siga as instruções na tela para inserir o IP do servidor e seu nome de usuário. Para abrir mais clientes, basta repetir o passo 3 em novos terminais.
5. Para sair do chat, digite o comando: `/sair`.

---

## Documentação Completa

Para informações mais detalhadas sobre o funcionamento dos sockets, decisões de arquitetura e exemplos de testes de mesa, consulte a documentação oficial do projeto:

[Ler documento completo](docs/socket.pdf)

[Vídeo explicativo](https://www.youtube.com/watch?v=y-3eakQpemc)

---

**Autores:** João Victor Reis Pires e Eduardo Oliveira Ferraz De Campos.

