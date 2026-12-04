from conexion_gns3 import configurar_y_consultar

R_CORE = {
    "nombre": "R-CORE",
    "device_type": "cisco_ios_telnet",
    "host": "127.0.0.1",
    "port": 5004,
    "username": "",
    "password": "",
    "secret": "",
}

CFG_R_CORE = [
    "hostname R-CORE",
    "interface GigabitEthernet0/1",
    "ip address 192.168.1.1 255.255.255.0",
    "no shutdown",
    "exit",
    "interface GigabitEthernet0/2",
    "ip address 192.168.2.1 255.255.255.0",
    "no shutdown",
    "exit",
]

SHOW_R_CORE = [
    "show ip interface brief",
    "show ip route",
]


def main() -> None:
    configurar_y_consultar(R_CORE, CFG_R_CORE, SHOW_R_CORE)


if __name__ == "__main__":
    main()