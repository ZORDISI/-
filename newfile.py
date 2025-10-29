import requests
import time
from socket import gaierror

def diagnose_internet():
    try:
        start_time = time.time()
        response = requests.get("https://api.github.com", timeout=10)
        end_time = time.time()
        
        if response.status_code == 200:
            speed = round(end_time - start_time, 2)
            return f"✅ Интернет есть! Скорость: {speed} сек."
            
    except requests.exceptions.ConnectionError as e:
        if "NameResolutionError" in str(e):
            return "❌ НЕТ ИНТЕРНЕТА: Не удается найти адрес сайта (DNS недоступен)"
        elif "Connection reset" in str(e):
            return "🔒 ДОСТУП ЗАБЛОКИРОВАН: Сайт заблокирован на уровне провайдера"
        else:
            return f"❌ Ошибка подключения: {e}"
            
    except Exception as e:
        return f"⚠️ Неизвестная ошибка: {e}"

# Проверка
if __name__ == "__main__":
    result = diagnose_internet()
    print("Диагностика сети:")
    print(result)