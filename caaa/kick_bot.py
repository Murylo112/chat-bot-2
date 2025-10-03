from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Configura o driver do Chrome
driver = webdriver.Chrome() # Certifique-se de que o chromedriver esteja no seu PATH ou especifique o caminho
driver.get("https://kick.com/seu_canal") # Substitua pelo URL do canal que você quer mandar mensagem

# --- Parte de Login (exemplo - pode variar) ---
# Você precisará encontrar os elementos de login e preenchê-los.
# Isso geralmente envolve encontrar o campo de username/email, password e o botão de login.
# Exemplo:
# username_field = driver.find_element(By.ID, "username-input")
# password_field = driver.find_element(By.ID, "password-input")
# login_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Login')]")
# username_field.send_keys("seu_usuario")
# password_field.send_keys("sua_senha")
# login_button.click()
# time.sleep(5) # Espera o login completar
# Exemplo para Opção C
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# service = Service(executable_path="/caminho/para/seu/chromedriver") # Ajuste o caminho
# driver = webdriver.Chrome(service=service)

# --- Enviando mensagem ---
try:
    # Encontre a caixa de texto do chat (pode variar, inspecione a página do Kick)
    # Use as ferramentas de desenvolvedor do navegador (F12) para encontrar o seletor correto
    chat_input = driver.find_element(By.XPATH, "//textarea[@placeholder='Send a message...']") # Exemplo
    
    message = "Olá, esta é uma mensagem automática!"
    chat_input.send_keys(message)
    chat_input.send_keys(Keys.RETURN) # Envia a mensagem pressionando Enter
    print(f"Mensagem enviada: {message}")

except Exception as e:
    print(f"Ocorreu um erro: {e}")
finally:
    time.sleep(10) # Para ver o resultado antes de fechar
    driver.quit()