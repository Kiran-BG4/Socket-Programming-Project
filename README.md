Secure Multi-Threaded Port Scanner with Service Detection

1. Project Overview & Problem Definition
This project is a low-level network security tool designed to identify active services on a target machine. In traditional networking, port scanning can be slow and data transmission of results is often insecure. 

**Objectives:**
* **Efficiency:** Use concurrency to scan 1024 ports in seconds.
* **Intelligence:** Implement "Banner Grabbing" to identify specific service versions (e.g., Apache, CUPS).
* **Security:** Establish a mandatory SSL/TLS encrypted tunnel to report findings to a central server, preventing packet sniffing.

2. System Architecture
The project follows a **Distributed Multi-Client Architecture**. 

- **The Scanner (Client):** The "Spy" agent. It travels to the **Target IP**, probes the ports, identifies the services, and packs the results into an encrypted briefcase.
- **The Result Server (HQ):** The central hub. It listens on a specific port, handles multiple scanners simultaneously using threading, and decrypts the incoming SSL reports.



3. Technical Implementation Details

### A. Low-Level Socket Programming
The scanner uses the Python `socket` module to interact directly with the TCP/IP stack. 
- `socket.connect_ex()`: Used to check if a port is open without raising exceptions.
- `socket.AF_INET` & `socket.SOCK_STREAM`: Used for IPv4 TCP communication.

### B. Service Detection (Banner Grabbing)
Once a port is found open, the scanner sends a small probe. The response (the "Banner") is captured to identify the software name and version.

*Example:* Identifying `Apache/2.4.58` on Port 80.

### C. Mandatory SSL/TLS Security
All communication between the Scanner and the Server is wrapped in an SSL context using `ssl.PROTOCOL_TLS_CLIENT/SERVER`. 
- **Encryption:** Protects scan results from being intercepted on the network.
- **Handshake:** Ensures that the Scanner is talking to the legitimate HQ server.

### D. Concurrency & Performance
- **Scanner:** Uses `ThreadPoolExecutor` to handle high request rates (scanning 100 ports at once).
- **Server:** Uses `threading.Thread` to remain non-blocking, allowing multiple scanners to report results at the same time.


4. Performance Evaluation
We measured the system under two different conditions to evaluate optimization:

| Configuration | Ports Scanned | Time Taken | Observation |
|:--- | :--- | :--- | :--- |
| **Sequential (1 Thread)** | 1024 | ~320 Seconds | Extremely slow; high latency. |
| **Concurrent (100 Threads)** | 1024 | ~12 Seconds | High throughput; optimized for speed. |

5. Optimization & Error Handling
During development, we refined the system to handle common networking edge cases:
1. **Socket Reuse:** Implemented `SO_REUSEADDR` to allow the server to restart immediately without "Address already in use" errors.
2. **Timeouts:** Set a 0.5s timeout on port probes to skip unresponsive or filtered ports quickly.
3. **Graceful Failures:** Added `try-except` blocks to handle SSL handshake failures or abrupt client disconnections.


6. How to Run

I. Setup Certificates (Server Side)
Ensure you have `server.crt` and `server.key` in the `certs/` folder.

II. Start the Server
```bash
python3 src/server.py
python3 src/scanner.py
