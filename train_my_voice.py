import os
import torch
from TTS.tts.models.xtts import XttsTrainer, XttsArgs, XttsAudioConfig
from TTS.tts.configs.xtts_config import XttsConfig
from TTS.utils.audio import AudioProcessor

# Конфигурация
OUTPUT_PATH = "./my_finetuned_model"
TRAIN_CSV = "./my_finetuned_model/train_metadata.csv"
EVAL_CSV = "./my_finetuned_model/eval_metadata.csv"
MODEL_PATH = "/home/wartorle/snap/code/220/.local/share/tts/tts_models--multilingual--multi-dataset--xtts_v2"
CONFIG_PATH = f"{MODEL_PATH}/config.json"

print("=" * 60)
print("🎤 ЗАПУСК ОБУЧЕНИЯ XTTS")
print("=" * 60)

# Проверяем наличие файлов
if not os.path.exists(TRAIN_CSV):
    print(f"❌ Не найден {TRAIN_CSV}")
    exit(1)
if not os.path.exists(EVAL_CSV):
    print(f"❌ Не найден {EVAL_CSV}")
    exit(1)

print(f"✅ Train CSV: {TRAIN_CSV}")
print(f"✅ Eval CSV: {EVAL_CSV}")
print(f"✅ Модель: {MODEL_PATH}")

# Создаем команду для запуска
cmd = f"""
python -m TTS.bin.train_xtts \\
    --model_path "{MODEL_PATH}" \\
    --config_path "{CONFIG_PATH}" \\
    --train_metadata "{TRAIN_CSV}" \\
    --eval_metadata "{EVAL_CSV}" \\
    --output_path "{OUTPUT_PATH}" \\
    --language "ru" \\
    --num_epochs 10 \\
    --batch_size 2 \\
    --grad_acumm 4 \\
    --mixed_precision True
"""

print("\n📋 Команда для запуска:")
print(cmd)

# Спрашиваем подтверждение
response = input("\n🚀 Запустить обучение? (y/n): ")
if response.lower() == 'y':
    os.system(cmd)
else:
    print("❌ Отменено")