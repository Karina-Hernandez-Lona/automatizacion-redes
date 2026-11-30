from conexion_gns3 import configurar_y_consultar

R1 = {
    "nombre": "R1",
    "device_type": "cisco_ios_telnet",
    "host": "127.0.0.1",
    "port": 5001,
    "username": "",
    "password": "",
    "secret": "",
}

R2 = {
    "nombre": "R2",
    "device_type": "cisco_ios_telnet",
    "host": "127.0.0.1",
    "port": 5002,
    "username": "",
    "password": "",
    "secret": "",
}

R_LAN = {
    "nombre": "R-LAN",
    "device_type": "cisco_ios_telnet",
    "host": "127.0.0.1",
    "port": 5003,
    "username": "",
    "password": "",
    "secret": "",
}

CFG_R1 = [
    "hostname R1",
    "interface GigabitEthernet0/0",
    "ip address 10.10.12.1 255.255.255.252",
    "no shutdown",
    "exit",
]

CFG_R2 = [
    "hostname R2",
    "interface GigabitEthernet0/0",
    "ip address 10.10.12.2 255.255.255.252",
    "no shutdown",
    "exit",
]

CFG_R_LAN = [
    "hostname R-LAN",
    "interface GigabitEthernet0/1",
    "ip address 192.168.10.1 255.255.255.0",
    "no shutdown",
    "exit",
]

SHOW_R1 = ["show ip interface brief", "ping 10.10.12.2"]
SHOW_R2 = ["show ip interface brief"]

SHOW_R_LAN = [
    "show ip interface brief",
    "show running-config interface GigabitEthernet0/1",
]

def main() -> None:
    configurar_y_consultar(R1, CFG_R1, SHOW_R1)
    configurar_y_consultar(R2, CFG_R2, SHOW_R2)
    configurar_y_consultar(R_LAN, CFG_R_LAN, SHOW_R_LAN)


if __name__ == "__main__":
    main()