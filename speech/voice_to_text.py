import speech_recognition as sr


class SpeechRecognizer:

    def __init__(self, audio_file):
        self.recognizer = None
        self.audio_file = audio_file

    def recognize_speech(self):
        r = sr.Recognizer()
        self.buffer = ""
        with sr.AudioFile(self.audio_file) as source:
            audio_data = r.record(source)
        try:
            recognized_text = r.recognize_google(audio_data, language="ru-RU")

            self.buffer += recognized_text + " "
            print(f"Распознанное слово: {recognized_text}")

            with open('text.txt', 'w', encoding='utf-8') as file:
                file.write(recognized_text)
                print('Распознанный текст: ', recognized_text)
        except sr.UnknownValueError:
            print("Аудио не распознано")
        except sr.RequestError as e:
            print("Не удалось получить результат; {0}".format(e))


        #TODO
        #убрать шум из файла

if __name__ == '__main__':
    # Пример использования
    recognizer = SpeechRecognizer('audio.wav')
    recognizer.recognize_speech()
