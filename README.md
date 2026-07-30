# 🦍 OogaBooga

### A simple real-time terminal messenger built with Python sockets

**OogaBooga** is a lightweight command-line chat application that lets multiple users communicate in real time through a central TCP server.

Built entirely with Python's standard library, OogaBooga focuses on keeping things simple, fast, and terminal-friendly. No database, web browser, or external framework is required.

---

## ✨ Features

* 💬 **Real-time messaging** between connected users
* 👥 **Multi-user support**
* 🌐 **TCP socket communication**
* 🧵 **Threaded server** — each client is handled independently
* 👤 **Username support**
* 📋 **Online user list**
* 🎨 **Colored terminal interface**
* 💻 **Linux / macOS / Windows friendly**
* ⚡ **Lightweight** — uses Python standard-library modules
* 🛑 **Graceful shutdown** with `Ctrl+C`
* 🖥️ **100% terminal based**

---

## 📸 Preview

<p align="center">
  <img src="https://github.com/user-attachments/assets/bdee4ce0-859d-4937-abaf-88dfef2696f6" alt="OogaBooga terminal preview" width="850">
</p>

---

## 🧠 How It Works

OogaBooga uses a simple **client-server architecture**.

```text
                 ┌─────────────────┐
                 │   OogaBooga     │
                 │     Server      │
                 │   TCP Socket    │
                 └────────┬────────┘
                          │
             ┌────────────┼────────────┐
             │            │            │
             ▼            ▼            ▼
        ┌─────────┐  ┌─────────┐  ┌─────────┐
        │ Client  │  │ Client  │  │ Client  │
        │ User A  │  │ User B  │  │ User C  │
        └─────────┘  └─────────┘  └─────────┘
```

### Server

`Server.py` creates a TCP server and waits for incoming connections.

When a user connects:

1. The client sends its username.
2. The server registers the user.
3. A dedicated thread handles the client.
4. Messages are received from the client.
5. The server broadcasts messages to the other connected users.
6. When a user disconnects, the server notifies everyone.

The server uses Python's `socket` and `threading` modules for networking and concurrent client handling.

### Client

`OogaBooga.py` connects to the server and provides the terminal interface.

The client:

* Connects to the specified IP and port
* Requests a username
* Sends messages to the server
* Receives messages in a separate thread
* Displays messages using a terminal-style chat box
* Shows currently connected users

---

## 🛠️ Technologies

| Technology           | Purpose                   |
| -------------------- | ------------------------- |
| 🐍 Python 3          | Main programming language |
| 🔌 TCP Sockets       | Network communication     |
| 🧵 Threading         | Handling multiple clients |
| 📦 JSON              | Message packet structure  |
| 🎨 ANSI Escape Codes | Terminal colors           |
| ⌨️ CLI               | User interface            |

The project currently consists primarily of `OogaBooga.py`, `Server.py`, and this README.

---

## 📂 Project Structure

```text
OogaBooga/
│
├── OogaBooga.py     # Chat client
├── Server.py        # Chat server
└── README.md        # Documentation
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/meslox/OogaBooga.git
cd OogaBooga
```

### 2. Check Python

Make sure Python 3 is installed:

```bash
python3 --version
```

No external Python packages are required.

---

# 🖥️ Running the Server

Start the server with:

```bash
python3 Server.py -p 3345
```

You should see:

```text
Server running... Ctrl+C to stop
```

The server listens on all network interfaces and accepts incoming TCP connections.

---

# 💬 Connecting a Client

From another terminal:

```bash
python3 OogaBooga.py -i 127.0.0.1 -p 3345
```

For a server running on another computer, replace `127.0.0.1` with the server's local IP address:

```bash
python3 OogaBooga.py -i 192.168.1.100 -p 3345
```

Then enter your username:

```text
Username: meslox
```

Once connected:

```text
Connection Established----------Ctrl+c to leave the chat----------Type 'list' to view

You joined the chat.....You are now ready to chat
```

The client supports `-i` for the server IP and `-p` for the server port.

---

## 👥 Multiple Users

You can run multiple clients and connect them to the same server.

Example:

```text
                    OogaBooga Server
                         :3345
                           │
             ┌─────────────┼─────────────┐
             │             │             │
             ▼             ▼             ▼
          Alice          Bob          Charlie
```

Messages sent by one client are broadcast to the other connected clients.

---

## 📋 View Online Users

Inside the chat, type:

```text
list
```

The client will display the users currently connected to the server.

Example:

```text
Online |--> Alice, Bob, Charlie
```

---

## ⌨️ Controls

| Input       | Action              |
| ----------- | ------------------- |
| `list`      | Show online users   |
| `Ctrl+C`    | Leave the chat      |
| `-h`        | Display help        |
| `-i <IP>`   | Specify server IP   |
| `-p <PORT>` | Specify server port |

---

## 🔧 Command Examples

### Show client help

```bash
python3 OogaBooga.py -h
```

### Start a server

```bash
python3 Server.py -p 3345
```

### Connect locally

```bash
python3 OogaBooga.py -i 127.0.0.1 -p 3345
```

### Connect over LAN

```bash
python3 OogaBooga.py -i 192.168.1.100 -p 3345
```

---

## 🔐 About Message Encoding

OogaBooga includes a custom character transformation function before messages are sent/displayed.

This is intended as a lightweight message transformation mechanism, **not cryptographic encryption**.

> ⚠️ Do not use OogaBooga for transmitting sensitive information over untrusted networks.

---

## 🌐 Network Requirements

For LAN communication:

* Both computers must be able to reach the server.
* The selected TCP port must be accessible through the server's firewall.
* Clients must use the server machine's local IP address.
* The same port must be specified on both server and client.

For example:

```text
Server IP : 192.168.1.100
Port      : 3345
```

Client:

```bash
python3 OogaBooga.py -i 192.168.1.100 -p 3345
```

---

## 🧪 Project Status

🚧 **Experimental / Educational**

OogaBooga is primarily a learning project focused on:

* Python networking
* TCP socket programming
* Client-server architecture
* Multithreading
* Terminal UI
* Basic message protocols

It is **not intended to be a production-grade secure messaging application**.

---

## 🗺️ Future Improvements

Some possible improvements:

* [ ] 🔒 Proper end-to-end encryption
* [ ] 🔑 Authentication / passwords
* [ ] 📨 Private messaging
* [ ] 🏠 Chat rooms
* [ ] 📎 File sharing
* [ ] 😀 Better terminal UI
* [ ] 💾 Message history
* [ ] 🔔 Notifications
* [ ] 🛡️ Better error handling
* [ ] 📡 Automatic server discovery
* [ ] 🔄 Reconnection support
* [ ] 📦 Configuration file
* [ ] 🧪 Automated tests

---

## 🤝 Contributing

Contributions, ideas, and improvements are welcome.

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature/my-feature
```

3. Make your changes
4. Commit your changes

```bash
git commit -m "Add my feature"
```

5. Push the branch

```bash
git push origin feature/my-feature
```

6. Open a Pull Request

---

## ⚠️ Disclaimer

OogaBooga is an educational networking project.

The custom message transformation used by the application should **not** be considered secure encryption. Avoid using the application to transmit passwords, personal information, or other sensitive data over untrusted networks.

---

## 📜 License

Add your preferred open-source license to the repository.

For example:

```text
MIT License
```

---

## ⭐ Support

If you find the project interesting, consider giving it a ⭐ on GitHub.

**Made with 🐍 Python and way too much terminal energy.**

---

<p align="center">
  <b>🦍 OogaBooga — Terminal messaging, but make it chaotic.</b>
</p>
