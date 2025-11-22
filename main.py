from qreader import QReader
import cv2

def read_qr_from_image(path):
    qreader = QReader()
    image = cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)

    decoded_text = qreader.detect_and_decode(image=image)

    if decoded_text:
        print(f'[+] Расшифрованный QR-код: {decoded_text}')
    else:
        print(f'[!] Код не найден или не читается!')

def read_qr_from_camera():
    qreader = QReader()

    cap = cv2.VideoCapture(0) # получаем видео-поток (если поставим 0, то будет читаться камера, либо указываем путь к видео-файлу)

    if not cap.isOpened():
        print('[!] Не удалось открыть видео или камеру!')
        return

    print('[+] Поток запущен! Наведите камеру на QR_код или передайте видео.\n Нажмите "q" в окне видео, чтобы выйти.')

    codes = set()

    while True:
        ret, frame = cap.read()
        if not ret:
            print('[!] Кадры закончились или поток недоступен.')

        image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        decoded_text = qreader.detect_and_decode(image=image_rgb)

        if decoded_text:
            print(f'расшифрованный QR-код: {decoded_text}')
            codes.add(decoded_text[0])


        cv2.imshow('QR Scanner', frame) # выводим распознаваемый кадр в окне

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    with open('CODES.txt', 'w', encoding='utf-8') as file:
        print('РАСШИФРОВАННЫЕ QR-КОДЫ:\n', file=file)

        for i, j in enumerate(codes, 1):
            print(f'[{i}] --- {j}', file=file)

    cap.release()
    cv2.destroyAllWindows()
    print('Поток остановлен!')


def main():
    print('Выберите режим: ')
    print('[1] - считает QR-код с изображения')
    print('[2] - считает QR-код с камеры/видео')

    choice = input('Введите 1 или 2: ')

    if choice == '1':
        image_path = input('Введите путь к изображению: ').strip()
        read_qr_from_image(image_path)
    elif choice == '2':
        read_qr_from_camera()
    else:
        print('[!] Некорректный выбор, повторите попытку')

if __name__ == '__main__':
    main()

