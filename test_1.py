from TTS.api import TTS
import os

print("=" * 60)
print("🇷🇺 РУССКИЙ СИНТЕЗ РЕЧИ")
print("=" * 60)

# Загружаем модель
print("\n📥 Загрузка XTTS...")
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

# Проверяем наличие тестового голосового файла
test_voice = "test_speaker.wav"
if not os.path.exists(test_voice):
    print(f"\n❌ Файл {test_voice} не найден!")
    print("Сначала создайте тестовый голосовой файл!")
    exit()

# Текст на русском
text = "Мы живем в удивительное время, когда технологии позволяют нам общаться с " \
"искусственным интеллектом, который учится понимать человеческую речь и эмоции. Нейросети " \
"уже сегодня могут не только синтезировать голос, но и передавать интонации, " \
"делая общение максимально естественным."
print(f"\n📝 Текст: '{text}'")
print(f"🎤 Голос: {test_voice}")

# Генерируем речь
output = "russian_speech.wav"
print("\n🔄 Генерация речи...")

tts.tts_to_file(
    text=text,
    speaker_wav=test_voice,
    language="ru",
    file_path=output
)

# Проверяем результат
if os.path.exists(output):
    size = os.path.getsize(output) / 1024
    print(f"\n✅ Готово! Файл: {output} ({size:.1f} КБ)")
    
    # Получаем информацию о файле
    import wave
    with wave.open(output, 'rb') as wav:
        frames = wav.getnframes()
        rate = wav.getframerate()
        duration = frames / rate
        print(f"   Длительность: {duration:.2f} сек")
        print(f"   Частота: {rate} Гц")
    
    print("\n🎧 Прослушать:")
    print(f"   aplay {output}")
else:
    print("\n❌ Ошибка при создании файла")