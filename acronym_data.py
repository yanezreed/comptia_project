list_of_acronyms = [

    ("RAM", "random access memory",
     "short term memory that the CPU uses for programs and data open right now, all data is wiped when the power goes off..."),

    ("ROM", "read only memory",
     "permanent memory, that keeps its contents when the power is turned off, often used to store firmware..."),

    ("DIMM", "dual inline memory module",
     "a full size memory stick, standardly used within common desktops and servers..."),

    ("SODIMM", "small outline dual inline memory module",
     "a smaller memory stick than `dimm` which is used in smaller laptops and mini computers..."),

    ("DDR", "Double Data Rate",
     "RAM that transfers data twice per clock cycle, DDR3, DDR4 and DDR5 are seperate generations and are not interchangeable..."),

    ("ECC", "Error Correcting Code",
     "RAM that can detect and fix single bit errors, used within servers..."),

    ("CPU", "Central Processing Unit",
     "The main chip that carries out the computers instructions..."),

    ("GPU", "Graphics Processing Unit",
     "A processor built for graphics, can be built into the CPU..."),

    ("PSU", "Power Supply Unit",
     "Converts mains AC power into the lower DC voltages..."),

    ("TDP", "Thermal Design Power",
     "Roughly how much heat a CPU or GPU produces under load, which tells you how much cooling is needed..."),

    ("SSD", "Solid State Drive",
     "Storage with no moving parts that uses flash memory..."),

    ("HDD", "Hard Disk Drive",
     "Storage that uses spinning magnetic platters. Cheaper than an SSD but slower and more easily damaged..."),

    ("NVMe", "Non-Volatile Memory Express",
     "A fast protocol for SSDs that runs over PCIe, usually on M.2 drives, much quicker than SATA..."),

    ("SATA", "Serial Advanced Technology Attachment",
     "The common interface for connecting internal hard drives, SSDs and optical drives..."),

    ("SAS", "Serial Attached SCSI",
     "A fast, reliable drive interface used mainly in servers and business storage..."),

    ("PCIe", "Peripheral Component Interconnect Express",
     "The high speed expansion slot on a motherboard, used for graphics cards, and network cards..."),

    ("RAID", "Redundant Array of Independent Disks",
     "Combines several drives into one logical unit for speed, protection against drive failure..."),

    ("NAS", "Network Attached Storage",
     "A storage device on the network that shares files with other computers..."),

    ("SAN", "Storage Area Network",
     "A dedicated high speed network that provides block level storage to servers..."),

    ("BIOS", "Basic Input/Output System",
     "Firmware on the motherboard that starts the hardware and then hands over to the operating system..."),

    ("UEFI", "Unified Extensible Firmware Interface",
     "The modern replacement for BIOS, supports very large drives, secure boot and a graphical menu..."),

    ("CMOS", "Complementary Metal Oxide Semiconductor",
     "A small battery backed memory on the motherboard that stores the BIOS/UEFI settings and the clock..."),

    ("POST", "Power-On Self-Test",
     "A quick hardware check the computer runs as it powers on, before the operating system loads, beep codes signal a failure..."),

    ("TPM", "Trusted Platform Module",
     "A chip on the motherboard that securely stores encryption keys, used by features such as bitlocker..."),

    ("UPS", "Uninterruptible Power Supply",
     "A battery backup that keeps equipment running briefly during a power cut and gives some protection from power problems..."),

    ("ESD", "Electrostatic Discharge",
     "A sudden flow of static electricity that may damage components, an anti static wrist strap helps prevent it..."),

    ("USB", "Universal Serial Bus",
     "The standard connector for peripherals such as keyboards, drives and phones. It can also supply power..."),

    ("HDMI", "High-Definition Multimedia Interface",
     "A digital connector that carries video and audio over a cable..."),

    ("DVI", "Digital Visual Interface",
     "An older video connector for monitors. It carries video only, with no audio..."),

    ("VGA", "Video Graphics Array",
     "An old analogue video connector, the blue 15-pin plug. Picture quality is limited..."),

    ("LCD", "Liquid Crystal Display",
     "A display that uses liquid crystals and a backlight to produce the picture..."),

    ("LED", "Light-Emitting Diode",
     "A small, efficient light source. In monitors it usually means the LCD is lit by LED backlights..."),

    ("OLED", "Organic Light-Emitting Diode",
     "A display where each pixel makes its own light. This gives true blacks and means no backlight is needed..."),

    ("IPS", "In-Plane Switching",
     "An LCD panel type with wide viewing angles and good colour accuracy..."),

    ("TN", "Twisted Nematic",
     "An LCD panel type with fast response times and a low cost, but weaker colours and narrower viewing angles..."),

    ("LAN", "Local Area Network",
     "A network covering a small area such as a home, an office or a building..."),

    ("WAN", "Wide Area Network",
     "A network that spans a large area and connects multiple LANs. The internet is the biggest one..."),

    ("PAN", "Personal Area Network",
     "A very small network around one person, such as a phone linked to Bluetooth devices..."),

    ("MAN", "Metropolitan Area Network",
     "A network that covers a city or a campus. Bigger than a LAN, smaller than a WAN..."),

    ("WLAN", "Wireless Local Area Network",
     "A LAN that uses wireless (Wi-Fi) instead of cables..."),

    ("VLAN", "Virtual Local Area Network",
     "A way of splitting one physical switch into separate logical networks..."),

    ("VPN", "Virtual Private Network",
     "An encrypted tunnel across an untrusted network such as the internet..."),

    ("NIC", "Network Interface Card",
     "The hardware that connects a computer to a network, either wired or wireless..."),

    ("MAC", "Media Access Control",
     "The unique hardware address built into a network adapter. It is written as six pairs of hex digits..."),

    ("SSID", "Service Set Identifier",
     "The name of a wireless network, the one you see in the Wi-Fi list..."),

    ("SOHO", "Small Office/Home Office",
     "Describes the small networks and equipment used in home offices and small businesses..."),

    ("ISP", "Internet Service Provider",
     "The company that provides your internet connection..."),

    ("DSL", "Digital Subscriber Line",
     "Internet delivered over telephone lines. The line can carry voice and data at the same time..."),

    ("PoE", "Power over Ethernet",
     "Sends power and data over the same Ethernet cable, for example to access points and IP cameras..."),

    ("UTP", "Unshielded Twisted Pair",
     "Ethernet cable with unshielded twisted pairs of wires. The common type for offices (Cat5e, Cat6)..."),

    ("STP", "Shielded Twisted Pair",
     "Ethernet cable with shielding to reduce interference. Used near electrical noise..."),

    ("QoS", "Quality of Service",
     "Settings that prioritise important traffic, such as voice and video, over other traffic..."),

    ("NAT", "Network Address Translation",
     "Lets many devices share one public IP address by translating their private addresses..."),

    ("APIPA", "Automatic Private IP Addressing",
     "The 169.254.x.x address a Windows PC gives itself when it cannot reach a DHCP server..."),

    ("PXE", "Preboot Execution Environment",
     "Lets a computer boot from the network. Used for remote operating system installs..."),

    ("WEP", "Wired Equivalent Privacy",
     "A very old wireless security standard. It is easily cracked and should not be used..."),

    ("WPA", "Wi-Fi Protected Access",
     "Wi-Fi security that replaced WEP. WPA2 and WPA3 are the stronger, current versions..."),

    ("TCP", "Transmission Control Protocol",
     "A reliable, connection-based protocol that checks data arrives complete and in order. Used by the web and email..."),

    ("UDP", "User Datagram Protocol",
     "A faster protocol with no delivery guarantee. Used for streaming, voice calls and DNS queries..."),

    ("DHCP", "Dynamic Host Configuration Protocol",
     "Automatically gives devices an IP address, subnet mask, gateway and DNS server (ports 67 and 68)..."),

    ("DNS", "Domain Name System",
     "Turns domain names such as example.com into IP addresses (port 53)..."),

    ("ARP", "Address Resolution Protocol",
     "Finds the MAC address that belongs to a known IP address on the local network..."),

    ("ICMP", "Internet Control Message Protocol",
     "Used for network diagnostics and error messages. Ping and traceroute use it..."),

    ("HTTP", "Hypertext Transfer Protocol",
     "The protocol for loading web pages, with no encryption (port 80)..."),

    ("HTTPS", "Hypertext Transfer Protocol Secure",
     "HTTP encrypted with TLS (port 443)..."),

    ("FTP", "File Transfer Protocol",
     "Transfers files between computers, with no encryption (ports 20 and 21)..."),

    ("SFTP", "SSH File Transfer Protocol",
     "Transfers files securely over SSH (port 22)..."),

    ("SSH", "Secure Shell",
     "Encrypted remote command-line access (port 22). It replaced Telnet..."),

    ("RDP", "Remote Desktop Protocol",
     "The Windows protocol that gives you a remote graphical desktop (port 3389)..."),

    ("SMB", "Server Message Block",
     "The Windows file and printer sharing protocol (port 445)..."),

    ("SMTP", "Simple Mail Transfer Protocol",
     "Sends email from a client to a server and between servers (port 25)..."),

    ("POP3", "Post Office Protocol version 3",
     "Downloads email from a server to one device, usually removing it from the server (port 110)..."),

    ("IMAP", "Internet Message Access Protocol",
     "Keeps email on the server so several devices stay in sync (port 143)..."),

    ("SNMP", "Simple Network Management Protocol",
     "Monitors and manages network devices such as switches and printers (ports 161 and 162)..."),

    ("LDAP", "Lightweight Directory Access Protocol",
     "Used to look up information in directory services such as Active Directory (port 389)..."),

    ("NFC", "Near Field Communication",
     "Very short-range wireless, only a few centimetres. Used for contactless payments and tap-to-pair..."),

    ("RFID", "Radio Frequency Identification",
     "Tags that are read using radio waves. Used in access cards and inventory tracking..."),

    ("GPS", "Global Positioning System",
     "A satellite system that lets a device work out its location..."),

    ("LTE", "Long-Term Evolution",
     "The 4G mobile data standard..."),

    ("GSM", "Global System for Mobile Communications",
     "A cellular standard that uses SIM cards. The basis of 2G mobile networks..."),

    ("SIM", "Subscriber Identity Module",
     "A small card that identifies a phone to the mobile network and holds the subscriber's details..."),

    ("IMEI", "International Mobile Equipment Identity",
     "A unique number that identifies a mobile phone's hardware. It can be used to block a stolen phone..."),

    ("MDM", "Mobile Device Management",
     "Software that lets an organisation manage, secure and remotely wipe company phones and tablets..."),

    ("VM", "Virtual Machine",
     "A software computer that runs its own operating system on top of a physical host..."),

    ("VDI", "Virtual Desktop Infrastructure",
     "Runs users' desktops as virtual machines on a central server..."),

    ("IaaS", "Infrastructure as a Service",
     "Cloud service that rents you virtual servers, storage and networking that you manage yourself..."),

    ("PaaS", "Platform as a Service",
     "Cloud service that gives you a platform to build and run apps without managing the servers..."),

    ("SaaS", "Software as a Service",
     "Cloud software used through a browser or app and fully managed by the provider, such as Microsoft 365..."),
]