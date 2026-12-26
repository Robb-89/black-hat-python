import threading as t
import socket as e 


Ip = '0.0.0.0' # change this
Port = 9995 # change this

def main():
    server = e.socket(e.AF_INET, e.SOCK_STREAM)
    server.bind((Ip, Port))
    server.listen(5)
    print(f'[*] Listening on {Ip}:{Port}')
    
    while True:
        client, address = server.accept()
        print(f'[*] Accepted connection from {address[0]}:{address[1]}')
        client_handler = t.Thread(target=handle_client, args=(client,))
        client_handler.start()

def handle_client(client_socket):
    with client_socket as sock:
        request = sock.recv(1024)
        print(f'[*] Recieved: {request.decode("utf-8")}')
        sock.send(b'ACK')

if __name__ == '__main__':
    main()