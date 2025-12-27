#!/bin/env python3
import socket
import threading
import signal
import sys
import json
import getopt

BLUE = '\033[94m'
RESET = '\033[0m'
RED = '\033[91m'
HOST = "0.0.0.0"
YELLOW = '\033[93m'
       
#PORT = 5002

clients = {}        # socket -> username
running = True
userlist=[]

def broadcast(message,username,type,sender=None):

    for client in list(clients):
        if client != sender:
            try:
                members=len(clients)
                packet=[type,username,message.strip(),members,userlist]
                client.send(json.dumps(packet).encode())
            except:
                client.close()
                clients.pop(client, None)


def handle_client(client):
    global userlist
    RED = '\033[91m'
    GREEN = '\033[92m'
    RESET = '\033[0m'
    try:
        # First message = username
        #userlist=[]
        username = client.recv(1024).decode().strip()
        clients[client] = username

        #changes
        userlist.append(username)
        print(userlist)
        print(clients)

        type="join"
        broadcast(f"{username} joined the chat\n", username,type,client)
        print(f"{GREEN}{username} connected{RESET}")

        while running:
            msg = client.recv(1024).decode()
            if not msg:
                break
            type="message"
            broadcast(msg,username,type,client)

    except:
        pass
    finally:
        username = clients.pop(client, "Unknown")
        userlist.remove(username)
        print(username)
        type='left'
        broadcast(f"{username} left the chat\n",username,type, client)
        client.close()
        print(f"{RED}{username} disconnected{RESET}")
        #print(clients)

def shutdown(sig=None, frame=None):
    global running
    print("\nShutting down server...")

    running = False
    for client in list(clients):
        try:
            client.close()
        except:
            pass

    server.close()
    sys.exit(0)



#port = 8080
#if is_port_in_use(port):
    #print(f"Port {port} is in use")
#else:
    #print(f"Port {port} is free")


def main_server(ip,port):
    global server
    signal.signal(signal.SIGINT, shutdown)

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((ip, port))
    server.listen()
    server.settimeout(1)

    print("Server running... Ctrl+C to stop")

    while running:
        try:
            client, addr = server.accept()
            threading.Thread(target=handle_client, args=(client,), daemon=True).start()
        except socket.timeout:
            continue
        except OSError:
            break
        
def port_check(port):
    host="127.0.0.1"
    if port<=65535 and port>0:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            return s.connect_ex((host, port)) == 0
    else:
        print(f"\n   {RED}Use a valid port you fool{RESET}")
        exit()
def main_part():
    argv=sys.argv[1:]
    if len(argv)==0:
        print('   Use any argument or -h')
    try:
        opts,get=getopt.getopt(argv,"hp:")
    except getopt.GetoptError:
        print("   Error in argument,use -h")
        sys.exit(2)
    for opt,val in opts:
        if opt=="-h":
            print(f"\n   For Select the port -->  '{BLUE}-p{RESET}'..........{YELLOW}0 to 65,535{RESET}")
            print(f"   example]->   'python Server.py {BLUE}-p 3345{RESET}'")
        elif opt=="-p":
            #print(val)
            try:
                port=int(val)
                
            except:
                print(F"{RED}   The port must be a number, not text!{RESET}...{val}{RED} X{RESET}")
                exit()
            if port_check(port):
                print(f"   Port {RED}{port}{RESET} is in use.....Select any other port")
            else:
                main_server(HOST,port)

if __name__=="__main__":
    main_part()

       


    

        
