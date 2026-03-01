from TTS.api import TTS
import torch
import os

print("=" * 50)
print("ПРОВЕРКА УСТАНОВКИ TTS")
print("=" * 50)

# Проверяем версии
print(f"PyTorch версия: {torch.__version__}")
print(f"CUDA доступна: {torch.cuda.is_available()}")

# Правильный способ получить версию TTS
try:
    # Первый способ - через __version__ (может не работать)
    print(f"TTS версия (__version__): {TTS.__version__}")
except AttributeError:
    print("TTS версия (__version__): не доступен")

try:
    # Второй способ - через _version
    print(f"TTS версия (_version): {TTS._version}")
except AttributeError:
    print("TTS версия (_version): не доступен")

# Третий способ - через importlib
import importlib.metadata
try:
    tts_version = importlib.metadata.version('TTS')
    print(f"TTS версия (importlib): {tts_version}")
except:
    print("TTS версия (importlib): не удалось определить")

# Проверяем доступные модели
print("\nДоступные модели:")
models = TTS().list_models()
print(f"Всего моделей: {len(models)}")
print(f"Примеры моделей: {models[:3]}")

# Тест с русской моделью
print("\n" + "=" * 50)
print("ТЕСТ СИНТЕЗА РЕЧИ")
print("=" * 50)

try:
    # Загружаем маленькую русскую модель для теста
    print("Загрузка модели (tts_models/ru/cv/vits)...")
    tts = TTS("tts_models/ru/cv/vits", progress_bar=True)
    
    # Синтезируем речь
    text = "Привет! Это тест установки TTS."
    output_file = "test_speech.wav"
    
    print(f"Генерация речи для текста: '{text}'")
    tts.tts_to_file(text=text, file_path=output_file)
    
    print(f"✅ Тест пройден! Файл сохранён: {output_file}")
    
    # Показываем размер файла
    if os.path.exists(output_file):
        size = os.path.getsize(output_file)
        print(f"Размер файла: {size} байт")
        
except Exception as e:
    print(f"❌ Ошибка при тестировании: {e}")
    print("\nВозможные причины:")
    print("1. Нет подключения к интернету для скачивания модели")
    print("2. Проблемы с доступом к HuggingFace")
    print("3. Недостаточно места на диске")

print("\n" + "=" * 50)
print("ПРОВЕРКА ЗАВЕРШЕНА")
print("=" * 50)
