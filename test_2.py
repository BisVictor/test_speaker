import os
from glob import glob
from TTS.api import TTS

dataset_path = "./my_voice_dataset"
output_wav = "my_voice_clone.wav"
text_to_speak = "Привет! Я могу говорить этим голосом."

# русская модель
model_name = "tts_models/ru/v3_1"  # модель точно умеет русский
tts = TTS(model_name, progress_bar=True, gpu=False)  # ставь gpu=True, если есть CUDA

audio_files = sorted(glob(os.path.join(dataset_path, "*.wav")))
if not audio_files:
    raise Exception("❌ WAV файлы не найдены в папке my_voice_dataset")

# берём первый WAV как голос спикера
speaker_wav = audio_files[0]

tts.tts_to_file(
    text=text_to_speak,
    speaker_wav=speaker_wav,  # указываем WAV
    file_path=output_wav
)

print(f"✅ Файл с твоим голосом создан: {output_wav}")