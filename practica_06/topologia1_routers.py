from netmiko import ConnectHandler


def configurar_y_consultar(dispositivo: dict, comandos_cfg: list[str], comandos_show: list[str]) -> None:
    nombre = dispositivo.get("nombre", dispositivo["host"])
    params = {k: v for k, v in dispositivo.items() if k != "nombre"}

    print(f"\n=== Conectando a {nombre} ({params['host']}:{params['port']}) ===")
    try:
        with ConnectHandler(**params) as conn:
            if params.get("secret"):
                conn.enable()

            if comandos_cfg:
                salida_cfg = conn.send_config_set(comandos_cfg)
                print(f"[Configuración aplicada en {nombre}]\n{salida_cfg}")
                conn.save_config()

            for cmd in comandos_show:
                salida_cmd = conn.send_command(cmd)
                print(f"--- {nombre} | {cmd} ---\n{salida_cmd}")

    except Exception as error:
        print(f"[Error en {nombre}]: {error}")