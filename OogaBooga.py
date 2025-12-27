#!/bin/env python3
import socket
import threading
import signal
import sys
import time
import json
import getopt
import string

running=True
userlist=[]
RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'




def encrypt(word):

    str(word)
    encrypt_word=""
    letters1=string.digits+string.ascii_lowercase+string.punctuation+" "+string.ascii_uppercase
    letters2=string.digits+string.ascii_lowercase+string.punctuation+" "+string.ascii_uppercase
    letters1=list(letters1)
    letters2=list(letters2)
    letters_rev=letters1
    letters_rev.reverse()
    #print(letters2)
    #print(letters_rev)
    wordlist=list(word)
    for let in word:
        if let not in letters2:
            encrypt_word+=let
        else:
            for letter in letters2:
                if let==letter:
                    index_number=letters2.index(let)
                    #print(index_number)
                    encrypt_word+=letters_rev[index_number]
    return encrypt_word



def Postman(ip,port):
    global client
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
   
    signal.signal(signal.SIGINT, shutdown)
    client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    ghost_im=ghost()
    print(f"{RED}{ghost_im}{RESET}")
    print("   Waiting for Connection....\n")
    #username_manage()

    while running:
        try:
            client.connect((ip,port))
            username=input(f"{BLUE}   Username: {RESET}")
            username=username.strip()
            client.send(str(username).encode())
            print('\n---------------------------------------------------------------------------------------')
            print(f"\n Connection Established----------{YELLOW}Ctrl+c to leave the chat{RESET}----------Type '{BLUE}list{RESET}' to view\n")
            print('---------------------------------------------------------------------------------------')
            print(f"   {GREEN}You joined the chat{RESET}.....You are now ready to chat\n")
            break
        except:
            pass

    
    
    threading.Thread(target=recieve).start()

    while running:
        try:
            #print(":",end="")
            mess=input(f"")
            if mess=="list":
                userlister(userlist)
            
            else:
                mess=encrypt(mess)
                client.send(str(mess).encode())
                mess_space=len(mess)
                print(" "*mess_space+" \\.......................message send\n")
        except Exception as errorr:
            print(errorr)
            print("Server is not Available23....")
            break

def recieve():
    global userlist
        
    global RED
    global GREEN
    global YELLOW
    global BLUE
    global RESET
    global userlist
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    while running:
        try:
            packet=client.recv(1024).decode()
            data=json.loads(packet)
            #print(data)
            if len(packet)==1:
                userlist=packet
            else:
                message=data[2]
                type=data[0]
                username=data[1]
                members=data[3]
                userlist=data[4]
                #print(userlist)
            if not packet and running==True:
                print("Server is not Available.... ctrl+c to stop")
                break
            else:
                message=message.strip()
                #print(message)
                if message!='' and type=='message':
                    chatbox(message,username)

                if type=="join":
                    print(f"   {GREEN}{message}....({members}){RESET}\n")
                    #print(message+"\n")
                if type=="left":
                    print(f"\n   {RED}{message}!....({members}){RESET}\n")
                if type=="list":
                    print("list")

        except:
            pass

            try:
                client.close()
            except:
                pass

            sys.exit(0)
            break 


def shutdown(sig=None, frame=None):
    global running
    if not running:
        return

    running = False
    print(f"\n{RED}   You leave the chat...{RESET}\n")

    try:
        client.shutdown(socket.SHUT_RDWR)
    except:
        pass

    try:
        client.close()
    except:
        pass

    sys.exit(0)
    exit()

def animate():
    while running:
        sys.stdout.write('\rloading |')
        time.sleep(0.1)
        sys.stdout.write('\rloading /')
        time.sleep(0.1)
        sys.stdout.write('\rloading -')
        time.sleep(0.1)
        sys.stdout.write('\rloading \\')
        time.sleep(0.1)
    sys.stdout.write('\rDone!     ')
#Postman(target_ip,port)

def chatbox(message,username):
    space=4
    #message=input("Enter a message: ")
    message=encrypt(message)
    if len(message)<=14:
        diff=18-len(message)
        num1=int(diff/2)
        num2=num1
        if num1*2!=diff:
            num1+=1
        #print(num1)
        print(" "*space+"."+"-"*16+".")
        print(" "*(space-1)+"|"+" "*18+"|")
        print(" "*(space-1)+"|"+" "*num1+f"{BLUE}{message}{RESET}"+" "*num2+"|")
        print(" "*(space-1)+"|"+" "*18+"|")
        print(" "*(space-1)+"'"+"-"*18+"_"+"\\ "+f"{YELLOW}{username}{RESET}")
        print("\n")
    if len(message)>14:
        #print(len(message))
        num=len(message)-15
         
        print(" "*space+"."+"-"*(17+num)+".")
        print(" "*(space-1)+"|"+" "*(19+num)+"|")
        print(" "*(space-1)+"|"+" "*2+f"{BLUE}{message}{RESET}"+" "*2+"|")
        print(" "*(space-1)+"|"+" "*(19+num)+"|")
        print(" "*(space-1)+"'"+"-"*(19+num)+"_"+"\\ "+f"{YELLOW}{username}{RESET}")
        print("\n")
def userlister(userlist):
    users=' '
    for user in userlist:
        users+=str(user)
        users+=' , '
    users=list(users)
    nub=len(users)
    users.pop(nub-2)
    users="".join(users)
    print(f"                    Online |-->{GREEN}{users}{RESET}")
def ghost():
    ghost_im="""⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⣤⣤⣀⣠⣶⣤⣄⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣶⡿⠟⠛⠉⠉⠉⠉⠉⠉⠛⠿⣝⡢⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⢞⡿⠋⢀⡴⢋⡀⠀⠀⠀⠀⠀⠀⠀⡈⠙⢮⣷⢤⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⢣⡟⠁⠀⠛⠴⠋⠀⠀⠀⠀⠀⠀⠀⠀⠈⠳⣄⠉⠙⠛⠛⠿⣶⣄⠀⠀⠀⢀⣀⡤⡤⢄⣀⠀⠀⠀⠀
⠀⣀⣠⣠⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⡿⠀⠀⠀⢀⣤⣤⣄⠀⠀⠀⢀⣤⣤⡀⠀⠀⠘⣶⣶⠾⠷⠶⠾⡿⠀⠀⡴⣻⠾⠋⠉⠻⣯⡳⡄⠀⠀
⢰⣿⠋⠙⠻⣝⢦⡀⠀⠀⠀⠀⠀⠀⢸⣿⠃⠀⠀⠀⣾⣿⣿⣿⡆⠀⢀⣾⣿⣿⣿⡆⠀⠀⢹⣿⠀⠀⠀⠀⠀⢠⣾⡿⠋⠀⠀⠀⠀⠈⢷⣱⡀⠀
⢸⣿⠀⠀⠀⠈⠳⣿⣦⡀⠀⠀⠀⠀⣿⡿⠀⠀⠀⠀⣿⣿⣿⣿⣷⠀⢸⣿⣿⣿⣿⣷⡀⠀⢸⣾⡄⠀⠀⠀⢀⣾⡟⠁⠀⠀⠀⢀⡀⠀⠈⣿⣧⠀
⠸⣿⡀⠀⠀⢠⠀⠈⠻⣿⣦⡀⠀⢸⣿⠇⠀⠀⢀⠀⢿⣿⣿⣿⡇⠀⠘⣿⣿⣿⣿⠇⢷⠀⠈⣿⢷⠀⠀⢀⣾⡿⠁⠀⠀⡖⠀⣾⠁⠀⠀⢹⣿⡀
⠀⢿⣧⠀⠀⠀⢧⠀⠀⠈⠳⣽⣶⣾⡟⠀⠀⢠⠏⡀⠈⠛⠛⠋⠀⠀⠀⠈⠻⠟⠋⠀⠘⣇⠀⠘⢯⣝⣶⣾⡿⠁⠀⠀⢸⠃⠀⡇⠀⠀⠀⠸⣿⡇
⠀⠈⢿⣇⠀⠀⠘⣇⠀⠀⠀⠀⠉⠉⠀⠀⣰⢏⡼⠁⠀⠀⠀⠀⢰⣿⣷⠀⠀⠀⠀⠀⠰⣌⠧⠀⠀⠈⠉⠁⠀⠀⠀⠀⡟⠀⠀⠀⠀⠀⠀⠀⣿⡇
⠀⠀⢸⣿⠀⠀⠀⢻⢀⡀⠀⠀⠀⠀⠀⠈⠁⠈⠀⠀⠀⠀⠀⠀⠘⠿⠟⠀⠀⠀⠀⠀⠀⠈⠁⠀⠀⠀⠀⠀⠀⠀⠀⢸⣇⣴⡶⣶⢶⣤⣀⠀⣿⡇
⠀⠀⢸⡿⠀⠀⠀⠘⡇⢧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⡟⠁⠀⢻⣷⣿⣿⣿⣿⠁
⠀⢠⣿⠇⠀⠀⠀⠀⠣⢸⡀⠘⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⢶⣄⣸⣿⣏⣿⣿⠿⠁
⠀⣼⡟⠀⠀⣀⣀⣀⡀⠀⣇⠀⠿     Ooga Booga Booga!⠀⠀  ⡄⠀⠀⠀⠀⠀⠀⠀⠈⠻⣿⡜⡇⠀⠀⠀
⠀⡏⣣⣴⣿⡿⢻⡏⠛⢿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣿⣼⡄⠀⠀
⠀⠹⣟⣿⢿⣿⣾⠀⠀⣠⣿⠂⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡄⠀⠀⠀⠀⠀⡼⠀⠀⠀⢠⠇⠀⠀⠀⠀⢀⣴⡟⡼⠁⠀⠀
⠀⠀⠈⠉⣹⢻⣷⡶⠟⠋⠁⠀⡀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⡴⠋⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⣸⣤⣶⣶⣶⣾⣛⡵⠚⠁⠀⠀⠀
⠀⠀⠀⠀⡻⣿⡁⠀⠀⠀⠀⢸⡇⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠉⠓⠒⠉⠁⠀⠀⣰⠃⠀⠀⠀⢸⠇⠀⠀⠀⣿⠏⠀⢾⡟⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠛⠿⢿⣿⣿⣶⣶⣾⡇⠀⠀⠀⡇⠀⠀⠀⠀⢆⠀⠀⠀⠀⠀⠀⠀⠀⣴⠃⠀⠀⠀⠀⣸⠀⠀⠀⠀⢿⣆⡀⢸⣿⡀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣤⣿⠃⠀⠀⠀⡇⠀⠀⡄⠀⠈⠳⣄⠀⠀⠀⠀⣠⠞⠁⠀⢠⠃⠀⠀⣿⠀⠀⠀⠀⠀⠉⠛⢿⣿⡇⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣷⣿⠋⠁⠀⠀⠀⢸⡇⠀⠀⠸⡄⠀⠀⠈⠙⠒⠒⠋⠁⠀⠀⠀⡞⠀⠀⠀⣿⠀⠀⠀⠀⠀⣀⣠⣼⢿⡇⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢯⣟⡷⢶⣤⣤⣀⢸⡇⠀⠀⠀⢣⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⠃⠀⠀⠀⣿⠾⠛⢻⣿⠿⠭⠿⠛⠉⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠙⢳⣿⠙⣿⠃⠀⠀⠀⠸⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⡾⠀⠀⠀⠀⠻⢷⣤⣼⣯⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⣿⡾⠛⠀⠀⠀⠀⠀⣧⠀⠀⠀⠀⠀⠀⠀⠀⢠⡇⠀⠀⠀⠀⠀⠀⠙⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣿⣟⠀⠀⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀⠀⠀⠀⠀⢸⡃⣀⣀⠀⠀⠀⠀⣠⣿⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⣿⣷⠦⣤⣤⠤⠤⣤⣿⣄⡀⠀⠀⠀⠀⠀⠀⢼⡟⠛⣿⣿⠿⠶⠾⠿⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠉⠉⠉⠉⠉⠛⢿⡿⣷⡀⠀⠀⠀⠀⠈⠻⣾⣿⠆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⣾⣷⠀⠀⠀⠀⠀⠀⢹⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣟⡟⠀⠀⠀⠀⠀⣠⡿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢨⣿⡇⠀⠀⠀⢀⡾⢻⠞⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣏⣧⠀⠀⠀⣾⣱⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⢮⣷⣄⣸⣷⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠿⠟⠀"""
    return ghost_im

#chatbox("meslox is great","meslox")
def port_check(ip,port):
    if port<=65535 and port>0:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            return s.connect_ex((ip, port)) == 0
    else:
        print(f"\n   {RED}Use a valid port you fool{RESET}")
        exit()

def ooga_booga():
    ip=""
    port=""
    argv=sys.argv[1:]
    if len(argv)==0:
        print("   Use any argument or -h")
        exit()
    try:
        opts,get=getopt.getopt(argv,"hi:p:")
    except getopt.GetoptError:
        print("Error in argument or use -h")
        sys.exit(0)

    for opt,val in opts:
        if opt=="-h":
            print(f"\n   For Server Port-->  '{BLUE}-p{RESET}'..........{YELLOW}0 to 65,535{RESET}")
            print(f"   For Server Ip  -->  '{BLUE}-i{RESET}'")
            print(f"\n   example]->   'python {GREEN}OogaBooga.py{RESET} {BLUE}-i{RESET} 127.0.0.1 {BLUE}-p{RESET} 3345'")
            sys.exit(0)
        elif opt=="-p":
            #print(f"port={val}")
            try:
                port=int(val)
                
            except:
                print(F"{RED}   The port must be a number, not text!{RESET}...{val}{RED} X{RESET}")
                sys.exit(0)

        elif opt=="-i":
            #print(f"Ip={val}")
            ip=str(val)
            #print(ip)
            
    if ip=="" or port=="":
        if ip=="":
            print("  You must select an ip")
        if port=="":
            print("  You must select a port")
        sys.exit(0)
    #if port_check(ip,port):
        #print(f"ready to communicate")
    Postman(ip,port)
    #else:
            #print("Not ready to communate")
if __name__=="__main__":
    ooga_booga()
