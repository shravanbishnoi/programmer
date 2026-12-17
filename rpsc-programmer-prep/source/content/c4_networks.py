from lib import *

subject("cn", "Data Communication & Computer Networks", 1,
        "Layers, switching, data link, MAC, IP, routing, TCP/UDP, application protocols, security and management.")

topic("cn", "n-basics", "Network models: OSI & TCP/IP, topologies", r"""
## OSI model — 7 layers (bottom → top)
Mnemonic: **P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way.

| # | Layer | Data unit | Devices / protocols |
|---|---|---|---|
| 7 | Application | data | HTTP, FTP, SMTP, DNS |
| 6 | Presentation | data | encryption, compression, SSL/TLS (classically) |
| 5 | Session | data | dialog control, sync points (RPC, NetBIOS) |
| 4 | Transport | segment | TCP, UDP — port addresses |
| 3 | Network | packet | IP, ICMP, routers — logical address |
| 2 | Data link | frame | Ethernet, PPP, switches, bridges — MAC address |
| 1 | Physical | bits | hubs, repeaters, cables |

## Encapsulation animation
```seq
actors: Application, Transport, Network, Data link, Physical
Application->Transport: DATA
Transport->Network: [TCP hdr | DATA] = segment
Network->Data link: [IP hdr | TCP hdr | DATA] = packet
Data link->Physical: [MAC hdr | IP | TCP | DATA | FCS] = frame
note: Physical layer sends the frame as bits; the receiver de-encapsulates bottom-up
```

## TCP/IP model
Application (OSI 5–7) · Transport · Internet · Network access (OSI 1–2). Original DoD model has **4** layers.

## Topologies
| Topology | Links for n nodes | Note |
|---|---|---|
| Mesh | n(n−1)/2 | most reliable, costly |
| Star | n | hub/switch is single point of failure |
| Bus | 1 backbone + n drops | collision-prone; terminators at ends |
| Ring | n | token passing |
| Tree | n−1 | hierarchical |

## Transmission modes
**Simplex** (keyboard→CPU, TV), **half duplex** (walkie-talkie), **full duplex** (telephone).

## Network types
PAN < LAN < MAN < WAN. Internet = network of networks.
""")

topic("cn", "n-physical", "Physical layer & switching", r"""
## Key formulas
| Concept | Formula |
|---|---|
| Nyquist (noiseless) | C = 2B log₂ L |
| Shannon (noisy) | C = B log₂(1 + SNR) |
| SNR in dB | 10 log₁₀ (S/N) |
| Transmission delay | L / R (bits / bandwidth) |
| Propagation delay | d / v |
| Baud rate | bit rate / bits per signal element |

## Encoding
- **NRZ-L, NRZ-I**, **Manchester** (Ethernet 10 Mbps; transition in middle of every bit), **Differential Manchester** (Token Ring).
- Block coding 4B/5B; scrambling B8ZS, HDB3.
- Modulation: ASK, FSK, PSK, **QAM** (amplitude + phase).

## Multiplexing
FDM (analogue, radio), **TDM** (synchronous/statistical), **WDM** (optical fibre), CDMA (codes).

## Media
| Guided | Unguided |
|---|---|
| Twisted pair (UTP Cat5/6, RJ-45) | Radio waves (omnidirectional) |
| Coaxial (BNC, cable TV) | Microwaves (line of sight) |
| Optical fibre (total internal reflection; single-mode / multi-mode) | Infrared (short range, TV remote) |

## Switching
```mermaid
flowchart LR
  S["Switching"] --> C["Circuit switching<br/>dedicated path, telephone"]
  S --> P["Packet switching"]
  S --> M["Message switching<br/>store & forward whole message"]
  P --> D["Datagram<br/>connectionless, IP"]
  P --> V["Virtual circuit<br/>connection-oriented, ATM, Frame Relay"]
```
Circuit switching: setup → data transfer → teardown; no per-packet header overhead, but wastes idle capacity.
""")

topic("cn", "n-datalink", "Data link: framing, error & flow control", r"""
## Framing
Character count, **byte stuffing** (flag + ESC), **bit stuffing** (HDLC flag 01111110 — insert 0 after five 1s), physical-layer violations.

## Error detection & correction
- **Parity** (detects odd number of bit errors), 2-D parity.
- **Checksum** (used in IP/TCP/UDP headers).
- **CRC**: divide data + (r zeros) by generator of degree r using XOR; remainder appended.
- **Hamming code**: corrects single-bit errors; parity bits at positions 1, 2, 4, 8…; need 2ʳ ≥ m + r + 1.
- Hamming distance d: detect d−1 errors, correct ⌊(d−1)/2⌋.

```steps
CRC: data 1101, generator 1011 (degree 3)
Append 3 zeros: 1101000
XOR: 1101 ⊕ 1011 = 0110 → bring down 0 → 1100 ⊕ 1011 = 0111
Bring down 0 → 1110 ⊕ 1011 = 0101 → bring down 0 → 1010 ⊕ 1011 = 0001
Remainder = 001
Transmitted codeword = 1101 001 → 1101001 (receiver divides it by 1011 and gets 000)
```

## Flow control & ARQ
| Protocol | Sender window | Receiver window | Retransmits |
|---|---|---|---|
| Stop-and-wait | 1 | 1 | lost frame |
| Go-Back-N | ≤ 2ᵐ − 1 | 1 | lost frame **and all after it** |
| Selective Repeat | ≤ 2ᵐ⁻¹ | ≤ 2ᵐ⁻¹ | only the lost frame |

Efficiency of stop-and-wait = 1 / (1 + 2a), where a = propagation delay / transmission delay. Sliding window efficiency = N / (1 + 2a) (max 1).

```seq
actors: Sender, Receiver
Sender->Receiver: Frame 0
Sender->Receiver: Frame 1 (lost ✘)
Sender->Receiver: Frame 2
Receiver->Sender: ACK 1 (Go-Back-N discards frame 2)
note: Timer for frame 1 expires
Sender->Receiver: Frame 1 (resent)
Sender->Receiver: Frame 2 (resent)
Receiver->Sender: ACK 3
```

## Protocols
**HDLC** (frames: I, S, U; NRM/ABM/ARM modes), **PPP** (LCP, NCP, PAP/CHAP authentication).
""")

topic("cn", "n-mac", "Multiple access, Ethernet & LAN devices", r"""
## Random access
| Protocol | Max throughput |
|---|---|
| Pure ALOHA | 18.4% (1/2e) at G = 0.5 |
| Slotted ALOHA | 36.8% (1/e) at G = 1 |
| CSMA | carrier sense before sending |
| **CSMA/CD** | wired Ethernet; detect collision, jam, **binary exponential backoff** |
| **CSMA/CA** | wireless 802.11; RTS/CTS, IFS, ACK (collisions can’t be detected) |

Minimum frame for CSMA/CD: transmission time ≥ 2 × propagation delay. Ethernet minimum frame = **64 bytes**, maximum = **1518 bytes** (payload 46–1500).

## Controlled & channelisation
Reservation, polling, **token passing** (Token Ring 802.5, FDDI). FDMA, TDMA, CDMA.

## IEEE 802 family
| Standard | Technology |
|---|---|
| 802.3 | Ethernet |
| 802.5 | Token Ring |
| 802.11 | Wi-Fi (WLAN) |
| 802.15 | Bluetooth / WPAN |
| 802.16 | WiMAX |
| 802.1Q | VLAN tagging |

## Devices by layer
```mermaid
flowchart LR
  L1["L1: Repeater, Hub"] --> L2["L2: Bridge, Switch"] --> L3["L3: Router"] --> L7["L4–7: Gateway"]
```
- Hub: one collision domain, one broadcast domain.
- Switch: each port = separate collision domain; one broadcast domain (unless VLANs).
- Router: separates broadcast domains.
- **MAC address**: 48 bits (6 bytes), first 24 bits = OUI (vendor).
""")

topic("cn", "n-network", "Network layer: IP addressing, subnetting, routing", r"""
## IPv4 classes
| Class | First octet | Default mask | Use |
|---|---|---|---|
| A | 1–126 | /8 | large networks |
| B | 128–191 | /16 | medium |
| C | 192–223 | /24 | small |
| D | 224–239 | — | multicast |
| E | 240–255 | — | reserved |
127.x.x.x = loopback. Private ranges: **10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16**.

## Subnetting
- Hosts per subnet = 2ʰ − 2 (h = host bits).
- Subnets = 2ˢ (s = borrowed bits).
- Block size = 256 − last non-255 mask octet.

```steps
Network 192.168.10.0/26 — find subnets
/26 → mask 255.255.255.192, borrowed 2 bits → 4 subnets
Block size 256 − 192 = 64 → subnets .0, .64, .128, .192
Hosts per subnet = 2⁶ − 2 = 62
Subnet .64: hosts .65–.126, broadcast .127
```

## IPv4 header (20–60 bytes)
Version, IHL, ToS, total length, identification, flags (DF, MF), **fragment offset (×8 bytes)**, **TTL**, protocol (TCP 6, UDP 17, ICMP 1), header checksum, source, destination.

## IPv6
128-bit address, hex colon notation, `::` compresses zeros once, fixed 40-byte header, no fragmentation by routers, no checksum, no broadcast (anycast instead).

## Supporting protocols
ARP (IP → MAC), RARP (MAC → IP), **ICMP** (ping, traceroute, errors), IGMP (multicast groups), DHCP (dynamic addressing, UDP 67/68), **NAT** (private ↔ public).

## Routing
| Distance vector | Link state |
|---|---|
| Bellman-Ford | Dijkstra |
| shares table with neighbours | floods LSAs to all |
| count-to-infinity problem (fix: split horizon, poison reverse) | faster convergence |
| **RIP** (hop count, max 15) | **OSPF** (cost, areas) |

**BGP** = path-vector, inter-domain (between autonomous systems). Intra-domain = IGP (RIP, OSPF, IS-IS); inter-domain = EGP (BGP).
""")

topic("cn", "n-transport", "Transport layer: TCP & UDP", r"""
## TCP vs UDP
| TCP | UDP |
|---|---|
| connection-oriented | connectionless |
| reliable, ordered, flow & congestion control | best effort |
| header 20–60 bytes | header **8 bytes** |
| HTTP, FTP, SMTP, SSH | DNS, DHCP, SNMP, TFTP, streaming, VoIP |

## TCP 3-way handshake
```seq
actors: Client, Server
Client->Server: SYN (seq = x)
Server->Client: SYN + ACK (seq = y, ack = x + 1)
Client->Server: ACK (ack = y + 1)
note: Connection ESTABLISHED — data can flow both ways
```

## Connection release (4-way)
```seq
actors: Client, Server
Client->Server: FIN
Server->Client: ACK
Server->Client: FIN
Client->Server: ACK
note: Client waits in TIME_WAIT for 2 × MSL before closing
```

## Congestion control
- **Slow start**: cwnd doubles every RTT until ssthresh.
- **Congestion avoidance**: +1 MSS per RTT (additive increase).
- Timeout → ssthresh = cwnd/2, cwnd = 1 (Tahoe). 3 duplicate ACKs → **fast retransmit / fast recovery** (Reno).
- Flow control uses the receiver’s **advertised window** (rwnd). Effective window = min(cwnd, rwnd).
- Silly window syndrome fix: **Nagle’s algorithm** (sender), Clark’s solution (receiver).

## Ports
Well-known 0–1023, registered 1024–49151, dynamic 49152–65535. A **socket** = IP + port.
""")

topic("cn", "n-app", "Application layer protocols & DNS", r"""
## Port cheat-sheet
| Protocol | Port | Transport |
|---|---|---|
| FTP | 20 (data), 21 (control) | TCP |
| SSH | 22 | TCP |
| Telnet | 23 | TCP |
| SMTP | 25 | TCP |
| DNS | 53 | UDP (TCP for zone transfer) |
| DHCP | 67/68 | UDP |
| TFTP | 69 | UDP |
| HTTP | 80 | TCP |
| POP3 | 110 | TCP |
| IMAP | 143 | TCP |
| SNMP | 161/162 | UDP |
| HTTPS | 443 | TCP |

## DNS resolution
```seq
actors: Browser, Local resolver, Root, TLD (.in), Authoritative
Browser->Local resolver: www.rpsc.rajasthan.gov.in ?
Local resolver->Root: query
Root->Local resolver: referral to .in servers
Local resolver->TLD (.in): query
TLD (.in)->Local resolver: referral to authoritative server
Local resolver->Authoritative: query
Authoritative->Local resolver: A record = IP address
Local resolver->Browser: IP address (cached for TTL)
```
Record types: **A** (IPv4), **AAAA** (IPv6), **CNAME** (alias), **MX** (mail), **NS** (name server), **PTR** (reverse), SOA, TXT.

## Email
SMTP = **push** (send, server-to-server); POP3 / IMAP = **pull** (retrieve). MIME allows non-ASCII attachments.

## HTTP
Stateless; methods GET, POST, PUT, DELETE, HEAD, OPTIONS. Status: 1xx info, **2xx success (200 OK)**, 3xx redirect (301, 302, 304), **4xx client error (403, 404)**, 5xx server error (500, 503). HTTP/1.1 persistent connections; cookies maintain state.
""")

topic("cn", "n-security", "Network security, firewalls & IDS/IPS", r"""
## Goals — CIA triad
**Confidentiality, Integrity, Availability** (+ authentication, non-repudiation).

## Cryptography
| Symmetric (one key) | Asymmetric (key pair) |
|---|---|
| DES (56-bit key), 3DES, **AES** (128/192/256), Blowfish, RC4 | **RSA**, Diffie–Hellman (key exchange), ECC, ElGamal |
| fast; key distribution problem | slow; solves key distribution |

- **Hash**: MD5 (128-bit), SHA-1 (160-bit), SHA-256. One-way, fixed length.
- **Digital signature**: hash signed with sender’s **private key**; verified with sender’s public key.
- **Confidential message**: encrypt with receiver’s **public key**.
- **PKI / CA** issues X.509 certificates. **SSL/TLS** secures HTTPS; **IPsec** (AH, ESP; transport & tunnel modes) secures IP; **VPN** builds tunnels.

## Firewalls
```mermaid
flowchart TB
  I["Internet"] --> FW1["Packet-filter firewall"] --> DMZ["DMZ: web, mail servers"] --> FW2["Internal firewall"] --> LAN["Private LAN"]
```
| Type | Layer | Note |
|---|---|---|
| Packet filter | 3–4 | checks IP/port; stateless |
| Stateful inspection | 3–4 | tracks connections |
| Application gateway (proxy) | 7 | content-aware, slower |
| Circuit-level gateway | 5 | validates TCP handshakes |

## IDS vs IPS
- **IDS** detects & alerts (passive, out of band). **IPS** sits inline and blocks.
- Methods: **signature-based** (known attacks, low false positives) vs **anomaly-based** (unknown attacks, more false positives).
- NIDS (network) vs HIDS (host). **Honeypot** lures attackers.

## Attacks
DoS/**DDoS**, IP spoofing, man-in-the-middle, phishing, SQL injection, XSS, ARP poisoning, replay, brute force, malware (virus needs a host, **worm** self-replicates over networks, **trojan** disguises itself, ransomware).
""")

topic("cn", "n-mgmt", "Network management & wireless", r"""
## SNMP
- Components: **manager** (NMS), **agent** (on device), **MIB** (database of managed objects, named by OIDs), **SMI** (rules for naming/types).
- Operations: GetRequest, GetNextRequest, GetBulk, SetRequest, Response, **Trap** (agent → manager, unsolicited).
- UDP ports **161** (agent) and **162** (traps). SNMPv3 adds authentication and encryption.

## FCAPS — ISO network management functions
**F**ault, **C**onfiguration, **A**ccounting, **P**erformance, **S**ecurity management.

## RMON
Remote monitoring MIB extension for LAN statistics.

## Tools
ping (ICMP echo), traceroute/tracert (TTL expiry), netstat, nslookup/dig, ipconfig/ifconfig, Wireshark (packet analyser).

## Wireless & mobile
- Wi-Fi 802.11 a/b/g/n/ac/ax; WPA2/WPA3 security (WEP is broken).
- Bluetooth (piconet: 1 master + up to 7 active slaves; scatternet).
- Cellular: 1G analogue → 2G GSM (TDMA) → 3G (CDMA/UMTS) → 4G LTE (OFDMA, all-IP) → 5G.
- Hidden & exposed terminal problems → RTS/CTS.
""")

mcqs("n-basics", [
 ("Which OSI layer is responsible for end-to-end delivery and port addressing?", "Network | Transport | Session | Data link", 1, "Transport layer."),
 ("Router operates at which OSI layer?", "Physical | Data link | Network | Transport", 2, "Network layer (routes packets)."),
 ("Encryption and compression are functions of the:", "Session layer | Presentation layer | Application layer | Transport layer", 1, "Presentation layer."),
 ("Dialog control and synchronisation are handled by:", "Transport layer | Session layer | Presentation layer | Network layer", 1, "Session layer."),
 ("Number of links in a fully connected mesh of 10 nodes:", "45 | 90 | 10 | 100", 0, "n(n−1)/2 = 45."),
 ("Data unit at the data link layer:", "Packet | Segment | Frame | Bit", 2, "Frame."),
 ("Walkie-talkie communication is:", "Simplex | Half duplex | Full duplex | Multiplex", 1, "Both directions but one at a time."),
 ("Which topology has a single point of failure at the centre?", "Mesh | Star | Ring | Bus", 1, "The central hub/switch."),
 ("The original TCP/IP (DoD) model has how many layers?", "4 | 5 | 7 | 3", 0, "Four (some texts show five)."),
 ("Which layer of OSI is closest to the user?", "Physical | Application | Session | Presentation", 1, "Application."),
 ("In a ring topology with token passing, collisions:", "Are frequent | Do not occur | Are detected by CSMA/CD | Need terminators", 1, "Only the token holder transmits."),
])

mcqs("n-physical", [
 ("Shannon capacity of a channel with B = 3000 Hz and SNR = 3:", "6000 bps | 3000 bps | 9000 bps | 12000 bps", 0, "C = 3000 log₂(4) = 6000."),
 ("Nyquist bit rate for a noiseless 3000 Hz channel with 2 signal levels:", "3000 bps | 6000 bps | 12000 bps | 1500 bps", 1, "2 × 3000 × log₂2 = 6000."),
 ("SNR of 1000 in decibels:", "20 dB | 30 dB | 10 dB | 100 dB", 1, "10 log₁₀ 1000 = 30 dB."),
 ("Manchester encoding has a transition:", "At the start of each 1 | In the middle of every bit | Only for 0s | Never", 1, "Mid-bit transition provides clocking."),
 ("WDM is used in:", "Twisted pair | Coaxial cable | Optical fibre | Radio", 2, "Wavelength division multiplexing for fibre."),
 ("Optical fibre works on the principle of:", "Refraction | Total internal reflection | Diffraction | Dispersion", 1, "TIR."),
 ("Telephone network traditionally uses:", "Packet switching | Circuit switching | Message switching | Cell switching", 1, "Dedicated circuit."),
 ("Virtual circuit packet switching is:", "Connectionless | Connection-oriented | Circuit switching | Broadcast", 1, "Setup phase then same path."),
 ("QAM combines:", "ASK and FSK | ASK and PSK | FSK and PSK | FDM and TDM", 1, "Amplitude + phase."),
 ("Connector used with UTP Ethernet cable:", "BNC | RJ-45 | RJ-11 | ST", 1, "RJ-45."),
 ("Transmission delay of a 1000-bit frame on a 1 Mbps link:", "1 ms | 1 µs | 10 ms | 0.1 ms", 0, "1000 / 10⁶ = 1 ms."),
 ("Microwave communication requires:", "Line of sight | Ionospheric reflection | Cable | Satellite only", 0, "Line-of-sight propagation."),
])

mcqs("n-datalink", [
 ("HDLC flag pattern is:", "01111110 | 11111111 | 10101010 | 01010101", 0, "Bit stuffing keeps it unique."),
 ("In bit stuffing, a 0 is inserted after:", "Four 1s | Five consecutive 1s | Six 1s | Every byte", 1, "After five consecutive 1s."),
 ("CRC: data 1101, generator 1011. Remainder:", "101 | 011 | 110 | 001", 3, "1101000 mod-2 divided by 1011 leaves 001."),
 ("Hamming distance 5 code can correct up to:", "1 error | 2 errors | 4 errors | 5 errors", 1, "⌊(5−1)/2⌋ = 2."),
 ("Number of redundant bits for 7 data bits in Hamming code:", "3 | 4 | 5 | 2", 1, "2ʳ ≥ 7 + r + 1 → r = 4."),
 ("Simple parity can detect:", "All errors | Odd number of bit errors | Burst errors always | Two-bit errors", 1, "Even-numbered flips go unnoticed."),
 ("In Go-Back-N with 3-bit sequence numbers, maximum sender window:", "8 | 7 | 4 | 3", 1, "2³ − 1 = 7."),
 ("In Selective Repeat with 3-bit sequence numbers, maximum window:", "8 | 7 | 4 | 3", 2, "2³⁻¹ = 4."),
 ("Receiver window size in Go-Back-N is:", "1 | N | 2ᵐ | 2ᵐ⁻¹", 0, "Accepts only in-order frames."),
 ("Stop-and-wait efficiency with a = 0.5:", "50% | 33% | 25% | 100%", 0, "1/(1+2×0.5) = 0.5."),
 ("PPP uses which protocol to set up the link?", "NCP | LCP | PAP | ARP", 1, "LCP; NCP configures network layer; PAP/CHAP authenticate."),
 ("HDLC frame used for flow & error control (no data):", "I-frame | S-frame | U-frame | Token", 1, "Supervisory frame."),
])

mcqs("n-mac", [
 ("Maximum throughput of pure ALOHA:", "36.8% | 18.4% | 50% | 100%", 1, "1/(2e)."),
 ("Maximum throughput of slotted ALOHA:", "18.4% | 36.8% | 25% | 50%", 1, "1/e."),
 ("Wired Ethernet uses:", "CSMA/CA | CSMA/CD | Token passing | Polling", 1, "Collision detection."),
 ("Wi-Fi (802.11) uses:", "CSMA/CD | CSMA/CA | Pure ALOHA | TDMA", 1, "Collision avoidance with RTS/CTS."),
 ("Ethernet minimum frame size:", "46 bytes | 64 bytes | 1500 bytes | 1518 bytes", 1, "64 bytes, so collisions are detected."),
 ("After collision Ethernet uses:", "Linear backoff | Binary exponential backoff | No backoff | Token wait", 1, "Wait random slots in 0…2ᵏ−1."),
 ("IEEE 802.11 is the standard for:", "Ethernet | Wireless LAN | Token Ring | Bluetooth", 1, "Wi-Fi."),
 ("Length of a MAC address:", "32 bits | 48 bits | 64 bits | 128 bits", 1, "6 bytes."),
 ("A switch breaks up:", "Broadcast domains | Collision domains | Both | Neither", 1, "Each port is its own collision domain."),
 ("Which device separates broadcast domains?", "Hub | Switch | Router | Repeater", 2, "Routers don’t forward broadcasts."),
 ("VLAN tagging standard:", "802.3 | 802.1Q | 802.11 | 802.5", 1, "802.1Q."),
 ("A hub works at:", "Physical layer | Data link layer | Network layer | Transport layer", 0, "Layer 1 multiport repeater."),
])

mcqs("n-network", [
 ("IP address 172.16.5.4 belongs to class:", "A | B | C | D", 1, "First octet 128–191."),
 ("Usable hosts in a /26 subnet:", "64 | 62 | 30 | 126", 1, "2⁶ − 2 = 62."),
 ("Broadcast address of 192.168.10.64/26:", "192.168.10.127 | 192.168.10.128 | 192.168.10.63 | 192.168.10.255", 0, "Block 64–127."),
 ("Default subnet mask of class C:", "255.0.0.0 | 255.255.0.0 | 255.255.255.0 | 255.255.255.255", 2, "/24."),
 ("Which is a private IP address?", "11.0.0.1 | 172.32.0.1 | 192.168.1.1 | 8.8.8.8", 2, "192.168.0.0/16 is private."),
 ("ARP maps:", "MAC to IP | IP to MAC | Name to IP | Port to IP", 1, "IP → MAC."),
 ("ping uses:", "TCP | UDP | ICMP | ARP", 2, "ICMP echo request/reply."),
 ("Size of an IPv6 address:", "32 bits | 64 bits | 128 bits | 256 bits", 2, "128 bits."),
 ("RIP uses which metric?", "Bandwidth | Hop count | Delay | Cost", 1, "Max 15 hops."),
 ("OSPF is a:", "Distance vector protocol | Link-state protocol | Path vector protocol | Static routing", 1, "Uses Dijkstra."),
 ("BGP is used for routing:", "Within an AS | Between autonomous systems | Within a LAN | For multicast only", 1, "Inter-domain path-vector protocol."),
 ("Count-to-infinity problem occurs in:", "Link state | Distance vector | Flooding | Static routing", 1, "Fixed partly by split horizon."),
 ("IPv4 header minimum size:", "20 bytes | 40 bytes | 8 bytes | 60 bytes", 0, "20 bytes (max 60)."),
 ("TTL field in IP is used to:", "Fragment packets | Prevent packets looping forever | Set priority | Check errors", 1, "Decremented at each hop."),
 ("Protocol number of TCP in the IP header:", "17 | 6 | 1 | 41", 1, "TCP 6, UDP 17, ICMP 1."),
 ("A /28 subnet mask is:", "255.255.255.240 | 255.255.255.224 | 255.255.255.248 | 255.255.255.192", 0, "28 bits → last octet 240."),
 ("Fragment offset in IPv4 is measured in units of:", "1 byte | 4 bytes | 8 bytes | 16 bytes", 2, "8-byte units."),
 ("NAT is mainly used to:", "Encrypt traffic | Map private to public addresses | Assign MAC addresses | Route between ASes", 1, "Conserves public IPv4."),
 ("Address 127.0.0.1 is:", "Broadcast | Loopback | Multicast | Private class C", 1, "Loopback."),
])

mcqs("n-transport", [
 ("UDP header size:", "8 bytes | 20 bytes | 16 bytes | 32 bytes", 0, "8 bytes."),
 ("TCP connection establishment uses:", "2-way handshake | 3-way handshake | 4-way handshake | No handshake", 1, "SYN, SYN-ACK, ACK."),
 ("Which uses UDP?", "HTTP | FTP | DNS queries | SMTP", 2, "DNS queries normally use UDP."),
 ("In slow start, congestion window grows:", "Linearly | Exponentially | Not at all | Logarithmically", 1, "Doubles every RTT."),
 ("On receiving 3 duplicate ACKs, TCP Reno performs:", "Slow start from 1 | Fast retransmit & fast recovery | Connection reset | Nothing", 1, "Fast retransmit."),
 ("TCP flow control uses:", "Congestion window | Receiver’s advertised window | TTL | Checksum only", 1, "rwnd."),
 ("Nagle’s algorithm addresses:", "Congestion collapse | Silly window syndrome at sender | Routing loops | Packet loss", 1, "Sender side."),
 ("A socket is identified by:", "IP only | Port only | IP address + port | MAC + port", 2, "IP + port."),
 ("Well-known port range:", "0–1023 | 1024–49151 | 49152–65535 | 0–65535", 0, "0–1023."),
 ("Server reply in TCP handshake with seq = y to client seq = x contains ack =", "x | x + 1 | y + 1 | y", 1, "Acknowledges x + 1."),
 ("TIME_WAIT state lasts:", "1 RTT | 2 × MSL | MSL/2 | Forever", 1, "Twice the maximum segment lifetime."),
 ("Which is NOT provided by UDP?", "Port numbers | Checksum | Reliable delivery | Multiplexing", 2, "UDP is best effort."),
])

mcqs("n-app", [
 ("Default port of HTTPS:", "80 | 443 | 8080 | 21", 1, "443."),
 ("FTP control connection uses port:", "20 | 21 | 22 | 23", 1, "21 control, 20 data."),
 ("SMTP port:", "25 | 110 | 143 | 53", 0, "25."),
 ("Which protocol retrieves mail and keeps it on the server across devices?", "POP3 | IMAP | SMTP | MIME", 1, "IMAP."),
 ("DNS record that maps a name to an IPv6 address:", "A | AAAA | MX | CNAME", 1, "AAAA."),
 ("MX record identifies:", "Mail server | Name server | Alias | Reverse lookup", 0, "Mail exchanger."),
 ("HTTP status 404 means:", "Server error | Not found | Forbidden | Moved permanently", 1, "Not found."),
 ("HTTP is:", "Stateful | Stateless | Connectionless at TCP | Session-based", 1, "Cookies add state."),
 ("TFTP uses:", "TCP port 69 | UDP port 69 | TCP port 21 | UDP port 53", 1, "UDP 69."),
 ("SSH port:", "21 | 22 | 23 | 25", 1, "22 (Telnet is 23, insecure)."),
 ("MIME is used for:", "Routing | Non-ASCII email content/attachments | File transfer | Name resolution", 1, "Multipurpose Internet Mail Extensions."),
 ("PTR records are used for:", "Forward lookup | Reverse DNS lookup | Mail routing | Aliases", 1, "IP → name."),
 ("HTTP status class for redirection:", "2xx | 3xx | 4xx | 5xx", 1, "3xx."),
 ("DHCP server listens on:", "UDP 67 | UDP 68 | TCP 67 | TCP 53", 0, "Server 67, client 68."),
])

mcqs("n-security", [
 ("AES is a:", "Asymmetric cipher | Symmetric block cipher | Hash function | Signature scheme", 1, "Symmetric block cipher (128-bit blocks)."),
 ("DES uses an effective key length of:", "56 bits | 64 bits | 128 bits | 40 bits", 0, "56 bits (64 with parity)."),
 ("A digital signature is created with the sender’s:", "Public key | Private key | Session key | Receiver’s public key", 1, "Private key; verified with public key."),
 ("For confidentiality with asymmetric crypto, the sender encrypts with:", "Own private key | Receiver’s public key | Receiver’s private key | Own public key", 1, "Only the receiver can decrypt."),
 ("MD5 produces a hash of:", "128 bits | 160 bits | 256 bits | 64 bits", 0, "128-bit digest."),
 ("SHA-1 digest length:", "128 bits | 160 bits | 256 bits | 512 bits", 1, "160 bits."),
 ("Which firewall works at the application layer?", "Packet filter | Proxy / application gateway | Stateless filter | Circuit-level gateway", 1, "Application gateway."),
 ("An IDS that matches known attack patterns is:", "Anomaly-based | Signature-based | Heuristic only | Host-only", 1, "Signature (misuse) detection."),
 ("Main difference between IDS and IPS:", "IPS only logs | IPS sits inline and can block | IDS blocks traffic | No difference", 1, "IPS is active prevention."),
 ("DMZ is a:", "Encryption method | Network segment for public-facing servers | Routing protocol | Virus type", 1, "Demilitarised zone between firewalls."),
 ("Malware that self-replicates across networks without a host program:", "Virus | Worm | Trojan | Spyware", 1, "Worm."),
 ("Diffie–Hellman is used for:", "Digital signature | Key exchange | Hashing | Compression", 1, "Secure key agreement."),
 ("IPsec mode that encrypts the entire IP packet:", "Transport mode | Tunnel mode | AH only | Plain mode", 1, "Tunnel mode (used in VPNs)."),
 ("RSA security relies on difficulty of:", "Discrete log | Factoring large integers | Sorting | Hash collisions", 1, "Integer factorisation."),
 ("CIA triad stands for:", "Control, Integrity, Access | Confidentiality, Integrity, Availability | Cipher, Identity, Authentication | Confidentiality, Identity, Access", 1, "Core security goals."),
])

mcqs("n-mgmt", [
 ("SNMP agents listen on UDP port:", "161 | 162 | 25 | 53", 0, "161; traps go to 162."),
 ("An unsolicited message from an SNMP agent to the manager is a:", "GetRequest | SetRequest | Trap | Response", 2, "Trap."),
 ("Database of managed objects in SNMP:", "SMI | MIB | OID | NMS", 1, "Management Information Base."),
 ("FCAPS stands for Fault, Configuration, Accounting, Performance and:", "Software | Security | Storage | Switching", 1, "Security management."),
 ("traceroute works by:", "Increasing TTL step by step | Sending ARP requests | Using DNS | SNMP polling", 0, "Each router returns ICMP time-exceeded."),
 ("Bluetooth piconet has at most how many active slaves?", "5 | 7 | 8 | 10", 1, "1 master + 7 active slaves."),
 ("Which wireless security protocol is considered broken?", "WPA2 | WPA3 | WEP | 802.1X", 2, "WEP."),
 ("SNMP version adding authentication and encryption:", "v1 | v2c | v3 | v2", 2, "SNMPv3."),
 ("4G LTE downlink uses:", "TDMA | CDMA | OFDMA | FDMA only", 2, "OFDMA."),
])

ff("Networks", """
OSI = Open Systems Interconnection
TCP = Transmission Control Protocol
UDP = User Datagram Protocol
IP = Internet Protocol
ICMP = Internet Control Message Protocol
IGMP = Internet Group Management Protocol
ARP = Address Resolution Protocol
RARP = Reverse Address Resolution Protocol
DHCP = Dynamic Host Configuration Protocol
DNS = Domain Name System
HTTP = HyperText Transfer Protocol
HTTPS = HyperText Transfer Protocol Secure
FTP = File Transfer Protocol
TFTP = Trivial File Transfer Protocol
SMTP = Simple Mail Transfer Protocol
POP3 = Post Office Protocol version 3
IMAP = Internet Message Access Protocol
MIME = Multipurpose Internet Mail Extensions
SNMP = Simple Network Management Protocol
MIB = Management Information Base
SMI = Structure of Management Information
RMON = Remote Network Monitoring
NAT = Network Address Translation
CIDR = Classless Inter-Domain Routing
VLSM = Variable Length Subnet Mask
RIP = Routing Information Protocol
OSPF = Open Shortest Path First
BGP = Border Gateway Protocol
AS = Autonomous System
MAC = Media Access Control
LLC = Logical Link Control
CSMA/CD = Carrier Sense Multiple Access with Collision Detection
CSMA/CA = Carrier Sense Multiple Access with Collision Avoidance
ARQ = Automatic Repeat reQuest
CRC = Cyclic Redundancy Check
FCS = Frame Check Sequence
HDLC = High-level Data Link Control
PPP = Point-to-Point Protocol
LCP = Link Control Protocol
NCP = Network Control Protocol
PAP = Password Authentication Protocol
CHAP = Challenge Handshake Authentication Protocol
ATM = Asynchronous Transfer Mode
ISDN = Integrated Services Digital Network
DSL = Digital Subscriber Line
FDDI = Fiber Distributed Data Interface
LAN = Local Area Network
MAN = Metropolitan Area Network
WAN = Wide Area Network
PAN = Personal Area Network
VLAN = Virtual Local Area Network
VPN = Virtual Private Network
WLAN = Wireless Local Area Network
FDM = Frequency Division Multiplexing
TDM = Time Division Multiplexing
WDM = Wavelength Division Multiplexing
CDMA = Code Division Multiple Access
OFDMA = Orthogonal Frequency Division Multiple Access
GSM = Global System for Mobile Communications
LTE = Long Term Evolution
QAM = Quadrature Amplitude Modulation
UTP = Unshielded Twisted Pair
STP = Shielded Twisted Pair
SNR = Signal-to-Noise Ratio
TTL = Time To Live
MSS = Maximum Segment Size
MSL = Maximum Segment Lifetime
MTU = Maximum Transmission Unit
RTT = Round Trip Time
QoS = Quality of Service
IDS = Intrusion Detection System
IPS = Intrusion Prevention System
DMZ = Demilitarized Zone
SSL = Secure Sockets Layer
TLS = Transport Layer Security
IPsec = Internet Protocol Security
AH = Authentication Header
ESP = Encapsulating Security Payload
PKI = Public Key Infrastructure
CA = Certificate Authority
AES = Advanced Encryption Standard
DES = Data Encryption Standard
RSA = Rivest–Shamir–Adleman
SHA = Secure Hash Algorithm
MD5 = Message Digest 5
DoS = Denial of Service
DDoS = Distributed Denial of Service
WEP = Wired Equivalent Privacy
WPA = Wi-Fi Protected Access
SSH = Secure Shell
URL = Uniform Resource Locator
""")
