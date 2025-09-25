from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException, StaleElementReferenceException
import time

def buscar_y_navegar_elemento_mx(url_inicial):
    driver = webdriver.Chrome()
    
    try:
      
        driver.set_page_load_timeout(10)
        driver.implicitly_wait(2)
        start_nav = time.time()
        driver.get(url_inicial)
        print(f"Navegado a página inicial: {url_inicial} ({time.time() - start_nav:.1f}s)")
        
        wait_corto = WebDriverWait(driver, 5)
        wait_largo = WebDriverWait(driver, 10)
        manejar_banner_cookies_rapido(driver)
        elemento_mx = encontrar_elemento_mx_rapido(driver, wait_corto)
        if not elemento_mx:
            print("No se encontró el elemento MX")
            return
        start_mx = time.time()
        href = elemento_mx.get_attribute("href")
        driver.get(href)
        print(f"Navegando a México... ({time.time() - start_mx:.1f}s)")
        
        wait_corto.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        manejar_banner_cookies_rapido(driver)
        start_busqueda = time.time()
        realizar_busqueda_rapida(driver, "playstation5")
        start_filtros = time.time()
        aplicar_filtros_ultra_rapidos(driver)
        start_orden = time.time()
        ordenar_por_precio_descendente_rapido(driver)
        start_producto = time.time()
        mostrar_5_poly_components_y_click(driver)
        print(f"Proceso de poly-components: ({time.time() - start_producto:.1f}s)")
        tiempo_total = time.time() - start_nav
        print(f"\nPROCESO COMPLETADO en {tiempo_total:.1f} segundos")
            
    except Exception as e:
        print(f"Error general: {e}")
    
    finally:
        print("\nPresiona Ctrl+C para cerrar.")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            driver.quit()
            print("Navegador cerrado.")

def mostrar_5_poly_components_y_click(driver):
    try:
        wait = WebDriverWait(driver, 10)
        
        print("\n" + "="*80)
        print("BUSCANDO ELEMENTOS CON CLASE 'poly-component__title'")
        print("="*80)
        poly_elements = wait.until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".poly-component__title"))
        )
        if not poly_elements:
            print(" No se encontraron elementos con clase 'poly-component__title'")
            return
        
        print(f"Encontrados {len(poly_elements)} elementos con clase 'poly-component__title'")
        elementos_a_mostrar = min(5, len(poly_elements))
        print(f"\nMOSTRANDO PRIMEROS {elementos_a_mostrar} PRODUCTOS:")
        print("="*80)
        
        for i in range(elementos_a_mostrar):
            try:
                elementos_actuales = driver.find_elements(By.CSS_SELECTOR, ".poly-component__title")
                if i < len(elementos_actuales):
                    elemento = elementos_actuales[i]
                    nombre = elemento.text.strip() if elemento.text else "Sin texto"
                    url = elemento.get_attribute('href') or "No disponible"
                    tag_name = elemento.tag_name
                    
                    print(f"\nProducto #{i+1}:")
                    print(f"Nombre: {nombre}")
                    print(f" URL: {url}")
                    print(f" Etiqueta: {tag_name}")
                    print(f"   {'─'*50}")
                    
            except StaleElementReferenceException:
                print(f"Producto #{i+1} se volvió obsoleto, buscando de nuevo...")
                try:
                    elementos_actuales = driver.find_elements(By.CSS_SELECTOR, ".poly-component__title")
                    if i < len(elementos_actuales):
                        elemento = elementos_actuales[i]
                        nombre = elemento.text.strip() if elemento.text else "Sin texto"
                        url = elemento.get_attribute('href') or "No disponible"
                        
                        print(f"\n Producto #{i+1} (reintento):")
                        print(f"Nombre: {nombre}")
                        print(f"URL: {url}")
                        print(f"   {'─'*50}")
                except Exception as e:
                    print(f"Error en reintento producto #{i+1}: {e}")
            except Exception as e:
                print(f"Error mostrando producto #{i+1}: {e}")
        if elementos_a_mostrar > 0:
            try:
                print(f"\nINTENTANDO HACER CLICK EN EL PRIMER PRODUCTO...")
                primer_elemento = wait.until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, ".poly-component__title"))
                )
                
                nombre_click = primer_elemento.text.strip() if primer_elemento.text else "Sin texto"
                url_click = primer_elemento.get_attribute('href') or "No disponible"
                
                print(f"  Producto a hacer click: {nombre_click}")
                print(f" URL: {url_click}")
                
                driver.execute_script("arguments[0].click();", primer_elemento)
                print("Click realizado exitosamente")
                
                time.sleep(3)
                mostrar_poly_components_nueva_pagina(driver)
                
            except StaleElementReferenceException:
                print("El elemento se volvió obsoleto al intentar hacer click")
                try:
                    elementos_frescos = driver.find_elements(By.CSS_SELECTOR, ".poly-component__title")
                    if elementos_frescos:
                        url_alternativa = elementos_frescos[0].get_attribute('href')
                        if url_alternativa and url_alternativa != "No disponible":
                            print(f"Navegando directamente a: {url_alternativa}")
                            driver.get(url_alternativa)
                            time.sleep(3)
                            mostrar_poly_components_nueva_pagina(driver)
                except Exception as e:
                    print(f"Error en alternativa de navegación: {e}")
            except Exception as e:
                print(f"Error al hacer click: {e}")
        
        print("="*80)
        
    except TimeoutException:
        print("Timeout: No se encontraron elementos con clase 'poly-component__title'")
    except Exception as e:
        print(f" Error buscando poly-components: {e}")

def mostrar_poly_components_nueva_pagina(driver):
    try:
        print("\n" + "="*80)
        print("="*80)
        
        # Esperar a que la página se estabilice
        time.sleep(2)
        
        # Buscar poly-components en la nueva página
        poly_elements_nuevos = driver.find_elements(By.CSS_SELECTOR, ".poly-component__title")
        
        if not poly_elements_nuevos:
            print("No se encontraron poly-components en la nueva página")
            return
        
        print(f"Encontrados {len(poly_elements_nuevos)} poly-components en la nueva página")
        
        # Mostrar los primeros 5 poly-components de la nueva página
        elementos_a_mostrar = min(5, len(poly_elements_nuevos))
        print(f"\nMOSTRANDO {elementos_a_mostrar} POLY-COMPONENTS DE LA NUEVA PÁGINA:")
        
        for i in range(elementos_a_mostrar):
            try:
                # Buscar elementos frescos en cada iteración
                elementos_actuales = driver.find_elements(By.CSS_SELECTOR, ".poly-component__title")
                if i < len(elementos_actuales):
                    elemento = elementos_actuales[i]
                    
                    nombre = elemento.text.strip() if elemento.text else "Sin texto"
                    url = elemento.get_attribute('href') or "No disponible"
                    
                    print(f"\nPoly-Component #{i+1} (nueva página):")
                    print(f"Nombre: {nombre}")
                    print(f"URL: {url}")
                    print(f"   {'─'*50}")
                    
            except StaleElementReferenceException:
                print(f"Poly-Component #{i+1} se volvió obsoleto")
            except Exception as e:
                print(f"Error mostrando poly-component #{i+1}: {e}")
        
        print("="*80)
        
    except Exception as e:
        print(f"Error mostrando poly-components de nueva página: {e}")

# Las funciones restantes se mantienen igual...
def manejar_banner_cookies_rapido(driver):
    start = time.time()
    try:
        selectores_prioritarios = [
            "button[data-testid='action:understood-button']",
            ".cookie-consent-banner-opt-out__container button",
            ".andes-cookie-banner button",
            "button[class*='cookie']",
            "button[class*='accept']"
        ]
        
        for selector in selectores_prioritarios:
            try:
                boton = WebDriverWait(driver, 0.5).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
                )
                if boton.is_displayed():
                    boton.click()
                    return
            except:
                continue
                
        if time.time() - start > 2:
            print("(continuando)")
            
    except Exception as e:
        pass

def encontrar_elemento_mx_rapido(driver, wait):
    try:
        estrategias = [
            lambda: driver.find_element(By.ID, "MX"),
            lambda: next((elem for elem in driver.find_elements(By.CLASS_NAME, "ml-site-link") 
                         if elem.get_attribute("id") == "MX"), None),
            lambda: next((elem for elem in driver.find_elements(By.CLASS_NAME, "ml-site-link")
                         if "mercadolibre.com.mx" in (elem.get_attribute("href") or "")), None)
        ]
        
        for estrategia in estrategias:
            try:
                elemento = estrategia()
                if elemento:
                    return elemento
            except:
                continue
                
        return None
        
    except Exception as e:
        print(f"Error buscando MX: {e}")
        return None

def realizar_busqueda_rapida(driver, termino_busqueda):
    wait = WebDriverWait(driver, 5)
    
    try:
        input_busqueda = wait.until(EC.element_to_be_clickable((By.ID, "cb1-edit")))
        input_busqueda.clear()
        input_busqueda.send_keys(termino_busqueda)
        input_busqueda.send_keys(Keys.ENTER)
        
        WebDriverWait(driver, 8).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".ui-search-result"))
        )
        
    except TimeoutException:
        buscar_boton_busqueda_rapido(driver, termino_busqueda)

def buscar_boton_busqueda_rapido(driver, termino_busqueda):
    try:
        boton = driver.find_element(By.CSS_SELECTOR, "button.nav-search-btn")
        boton.click()
        
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".ui-search-result"))
        )
        
    except Exception as e:
        print(f"")

def aplicar_filtros_ultra_rapidos(driver):
    """⚡ Aplicar filtros con esperas mínimas"""
    wait = WebDriverWait(driver, 5)
    
    try:
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "ui-search-filter-dl")))
        
        filtros_a_aplicar = [
            ("Condición", "Nuevo"),
            ("Origen del envío", "Local")
        ]
        
        for nombre_filtro, opcion in filtros_a_aplicar:
            aplicar_filtro_individual_rapido(driver, nombre_filtro, opcion)
        
    except Exception as e:
        print(f"Error en filtros: {e}")

def aplicar_filtro_individual_rapido(driver, nombre_filtro, opcion):
    try:
        contenedores_filtro = driver.find_elements(By.CLASS_NAME, "ui-search-filter-dl")
        
        for contenedor in contenedores_filtro:
            try:
                titulo = contenedor.find_element(By.CLASS_NAME, "ui-search-filter-dt-title")
                if nombre_filtro in titulo.text:
                    opciones = contenedor.find_elements(By.CSS_SELECTOR, "a.ui-search-link")
                    for opcion_elem in opciones:
                        nombre_span = opcion_elem.find_element(By.CLASS_NAME, "ui-search-filter-name")
                        if opcion in nombre_span.text:
                            opcion_elem.click()
                            return True
            except:
                continue
                
        return False
        
    except Exception as e:
        print(f"Error con filtro {nombre_filtro}: {e}")
        return False

def ordenar_por_precio_descendente_rapido(driver):
    wait = WebDriverWait(driver, 5)
    
    try:
        selectores_dropdown = [
            "[data-testid='sorting-dropdown']",
            ".andes-dropdown__trigger",
            "select[class*='sort']"
        ]
        
        for selector in selectores_dropdown:
            try:
                dropdown = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))
                dropdown.click()
                opcion = encontrar_opcion_ordenamiento_rapido(driver)
                if opcion:
                    opcion.click()
                    return
            except:
                continue
                
        print("No se pudo ordenar")
        
    except Exception as e:
        print(f"Error en ordenamiento: {e}")

def encontrar_opcion_ordenamiento_rapido(driver):
    try:
        textos_opcion = [
            "Mayor precio",
            "Precio descendente", 
            "Más caros",
            "Highest price",
            "Price descending"
        ]
        
        for texto in textos_opcion:
            try:
                opcion = driver.find_element(By.XPATH, f"//*[text()='{texto}']")
                return opcion
            except:
                continue
                
        return None
        
    except Exception as e:
        print(f"Error buscando opción: {e}")
        return None

# Ejecutar la función
if __name__ == "__main__":
    url_inicial = "https://www.mercadolibre.com/"  
    start_total = time.time()
    buscar_y_navegar_elemento_mx(url_inicial)
    print(f"TIEMPO TOTAL DE EJECUCIÓN: {time.time() - start_total:.1f} segundos")