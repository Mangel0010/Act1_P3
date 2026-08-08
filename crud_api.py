import requests
import json

BASE_URL = "https://jsonplaceholder.typicode.com"
POSTS_ENDPOINT = f"{BASE_URL}/posts"

def make_request(method, url, data=None, params=None, timeout=10):
    try:
        if method.upper() == 'GET':
            response = requests.get(url, params=params, timeout=timeout)
        elif method.upper() == 'POST':
            response = requests.post(url, json=data, timeout=timeout)
        elif method.upper() == 'PUT':
            response = requests.put(url, json=data, timeout=timeout)
        elif method.upper() == 'DELETE':
            response = requests.delete(url, timeout=timeout)
        else:
            raise ValueError("Método no soportado")
        
        print(f"Status Code: {response.status_code}")
        if response.text:
            try:
                print("Response:", json.dumps(response.json(), indent=2, ensure_ascii=False))
            except:
                print("Response (text):", response.text)
        else:
            print("Response: (empty)")
        print("-" * 50)
        return response
    except requests.exceptions.ConnectionError:
        print("Error de conexión: No se pudo conectar al servidor.")
    except requests.exceptions.Timeout:
        print("Error: Tiempo de espera agotado.")
    except requests.exceptions.RequestException as e:
        print(f"Error en la solicitud: {e}")
    return None

def main():
    print("=== CRUD Operations on /posts ===")
    
    # 1. GET /posts - Solicitar y mostrar únicamente los primeros 2 posts
    print("\n1. GET /posts (primeros 2 posts)")
    make_request('GET', POSTS_ENDPOINT, params={'_limit': 2})
    print("\n" + "="*50 + "\n")
    
    # 2. POST /posts
    print("\n2. POST /posts - Crear nuevo post")
    new_post = {
        "title": "Mi nuevo post desde Python",
        "body": "Este es el contenido del nuevo post creado con requests.",
        "userId": 1
    }
    make_request('POST', POSTS_ENDPOINT, data=new_post)
    
    # 3. PUT /posts/1
    print("\n3. PUT /posts/1 - Actualizar post con ID 1")
    updated_data = {
        "id": 1,
        "title": "Título actualizado",
        "body": "Contenido actualizado del post 1",
        "userId": 1
    }
    make_request('PUT', f"{POSTS_ENDPOINT}/1", data=updated_data)
    
    # 4. DELETE /posts/1
    print("\n4. DELETE /posts/1 - Eliminar post con ID 1")
    make_request('DELETE', f"{POSTS_ENDPOINT}/1")

if __name__ == "__main__":
    main()