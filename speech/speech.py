import speech_recognition as sr

class SpeechRecognizer:

    def __init__(self, audio_file):
        self.audio_file = audio_file

    def recognize_speech(self):
        r = sr.Recognizer()
        with sr.AudioFile(self.audio_file) as source:
            audio_text = r.record(source)
        try:
            recognized_text = r.recognize_google(audio_text, language='ru-RU')
            with open('text.txt', 'w', encoding='utf-8') as file:
                file.write(recognized_text)
        except sr.UnknownValueError:
            print("Google Speech Recognition could not understand audio")
        except sr.RequestError as e:
            print("Could not request results from Google Speech Recognition service; {0}".format(e))


if __name__ == '__main__':
    # Пример использования
    recognizer = SpeechRecognizer('sasha_shosse.wav')
    recognizer.recognize_speech()