import urllib.request
import json

def main():
    url = "https://jsonplaceholder.typicode.com/users"
    
    print("[RED] Iniciando petición HTTP GET a:", url)
    
    try:
        with urllib.request.urlopen(url) as respuesta:
            datos_red_bytes = respuesta.read()
            
            datos_python = json.loads(datos_red_bytes.decode('utf-8'))
            print("[RED] ¡Datos descargados y decodificados con éxito!\n")
            
    except Exception as e:
        print(f"[ERROR] Fallo en la comunicación de red: {e}")
        return

    print("+" + "-"*65 + "+")
    print("|              REPORTE GERENCIAL DE TALENTO HUMANO                |")
    print("+" + "-"*65 + "+")
    print(f"| {'NOMBRE COMPLETO':<30} | {'EMPRESA':<30} |")
    print("+" + "-"*65 + "+")
    
    # JSONPlaceholder devuelve directamente una lista de usuarios
    lista_usuarios = datos_python
    
    for usuario in lista_usuarios:
        # Descartamos los campos irrelevantes y extraemos solo lo de valor
        nombre_completo = usuario.get('name', 'Desconocido')
        
        empresa_info = usuario.get('company', {})
        nombre_empresa = empresa_info.get('name', 'No especificado')
        print(f"| {nombre_completo:<30} | {nombre_empresa:<30} |")
        
    print("+" + "-"*65 + "+")
    print("\n[INFO] Procesamiento finalizado. Los datos crudos irrelevantes (IDs, contraseñas, avatares) han sido descartados.")

if __name__ == "__main__":
    main()
