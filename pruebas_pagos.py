import requests

BASE_URL = 'http://127.0.0.1:8000/api/'

# 1. Obtener token JWT (login)
def obtener_token(usuario, password):
    url = BASE_URL + 'token/'
    resp = requests.post(url, data={'username': usuario, 'password': password})
    if resp.status_code == 200:
        tokens = resp.json()
        return tokens['access'], tokens['refresh']
    else:
        print('Error login:', resp.status_code, resp.text)
        return None, None

# 2. Crear un pedido (requiere token)
def crear_pedido(token, mesa_id, items):
    url = BASE_URL + 'pedidos/'
    headers = {'Authorization': f'Bearer {token}'}
    payload = {
        'mesa': mesa_id,
        'items': items
    }
    resp = requests.post(url, json=payload, headers=headers)
    print('Crear pedido:', resp.status_code)
    print(resp.json())
    return resp.json() if resp.status_code == 201 else None

# 3. Hacer un pago para un pedido
def crear_pago(token, pedido_id, metodo, monto, entregado):
    url = BASE_URL + 'pagos/'
    headers = {'Authorization': f'Bearer {token}'}
    payload = {
        'pedido': pedido_id,
        'metodo': metodo,
        'monto': monto,
        'entregado': entregado
    }
    resp = requests.post(url, json=payload, headers=headers)
    print('Crear pago:', resp.status_code)
    print(resp.json())
    return resp.json() if resp.status_code == 201 else None

if __name__ == '__main__':
    # Cambia por usuario y contraseña válidos en tu sistema
    usuario = 'admin'
    password = 'admin'

    access_token, refresh_token = obtener_token(usuario, password)
    if not access_token:
        exit(1)

    # Ejemplo items para crear pedido (producto_id y cantidad)
    items = [
        {'producto_id': 1, 'cantidad': 2},
        {'producto_id': 3, 'cantidad': 1}
    ]

    pedido = crear_pedido(access_token, mesa_id=1, items=items)
    if not pedido:
        exit(1)

    # Pagar el pedido
    pago = crear_pago(access_token, pedido_id=pedido['id'], metodo='efectivo', monto=pedido['total'], entregado=10000)
