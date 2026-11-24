def update_server_conf(path, key, value):
    with open(path, 'r') as file:
        lines = file.readlines()
    with open(path, 'w') as file:
        for line in lines:
            if line.strip().startswith(key + '=') or line.strip().startswith(key + ' ='):
                file.write(f"{key} = {value}\n")
            else:
                file.write(line)

update_server_conf('server.conf', 'MAX_CONNECTIONS', '1000')
