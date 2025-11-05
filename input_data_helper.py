"""
Вспомогательный скрипт для ввода данных измерений
со схемы тела тяжелоатлета
"""

import json
from biomechanical_analysis import BiomechanicalAnalyzer, Segment

def input_measurements():
    """
    Интерактивный ввод данных измерений
    """
    print("=" * 70)
    print("ВВОД ИСХОДНЫХ ДАННЫХ ДЛЯ БИОМЕХАНИЧЕСКОГО АНАЛИЗА")
    print("=" * 70)
    print("\nВНИМАНИЕ: Все измерения производятся со схемы (масштаб 1:10)")
    print("Измеренные значения в миллиметрах умножаются на 10\n")
    
    # Основные параметры
    print("1. ОСНОВНЫЕ ПАРАМЕТРЫ:")
    body_weight = float(input("   Масса тела спортсмена (кг): "))
    barbell_weight = float(input("   Масса штанги (кг): "))
    athlete_height = float(input("   Рост спортсмена (см): "))
    
    print("\n2. КООРДИНАТЫ СУСТАВОВ (измерьте со схемы, масштаб 1:10):")
    print("   Введите координаты в формате: X Y (через пробел)")
    print("   Или нажмите Enter для использования значений по умолчанию\n")
    
    joints = {}
    joint_names = [
        ('голова_верх', 'Верхняя точка головы'),
        ('шея', 'Шея (основание головы)'),
        ('плечо_правое', 'Правое плечо'),
        ('плечо_левое', 'Левое плечо'),
        ('локоть_правый', 'Правый локоть'),
        ('локоть_левый', 'Левый локоть'),
        ('кисть_правая', 'Правая кисть'),
        ('кисть_левая', 'Левая кисть'),
        ('таз', 'Таз (центр)'),
        ('бедро_правое', 'Правое бедро (верх)'),
        ('бедро_левое', 'Левое бедро (верх)'),
        ('колено_правое', 'Правое колено'),
        ('колено_левое', 'Левое колено'),
        ('голеностоп_правый', 'Правый голеностоп'),
        ('голеностоп_левый', 'Левый голеностоп'),
        ('стопа_правая', 'Правая стопа (конец)'),
        ('стопа_левая', 'Левая стопа (конец)'),
    ]
    
    for joint_key, joint_label in joint_names:
        user_input = input(f"   {joint_label}: ").strip()
        if user_input:
            try:
                x, y = map(float, user_input.split())
                joints[joint_key] = (x, y)
            except ValueError:
                print(f"   Ошибка ввода, используем значение по умолчанию")
                joints[joint_key] = (0, 0)
        else:
            # Значения по умолчанию (пример)
            default_values = {
                'голова_верх': (400, 900),
                'шея': (400, 850),
                'плечо_правое': (350, 800),
                'плечо_левое': (450, 800),
                'локоть_правый': (300, 700),
                'локоть_левый': (500, 700),
                'кисть_правая': (280, 600),
                'кисть_левая': (520, 600),
                'таз': (400, 600),
                'бедро_правое': (380, 500),
                'бедро_левое': (420, 500),
                'колено_правое': (380, 300),
                'колено_левое': (420, 300),
                'голеностоп_правый': (380, 100),
                'голеностоп_левый': (420, 100),
                'стопа_правая': (380, 50),
                'стопа_левая': (420, 50),
            }
            joints[joint_key] = default_values.get(joint_key, (0, 0))
            print(f"   Использовано значение по умолчанию: {joints[joint_key]}")
    
    print("\n3. КООРДИНАТЫ ШТАНГИ:")
    barbell_input = input("   Центр штанги (X Y) или Enter для значения по умолчанию: ").strip()
    if barbell_input:
        try:
            x, y = map(float, barbell_input.split())
            barbell_center = (x, y)
        except ValueError:
            barbell_center = (400, 650)
    else:
        barbell_center = (400, 650)
        print(f"   Использовано значение по умолчанию: {barbell_center}")
    
    print("\n4. ДЛИНЫ СЕГМЕНТОВ (измерьте со схемы, масштаб 1:10):")
    print("   Введите длину в мм или Enter для значения по умолчанию\n")
    
    segment_lengths = {}
    segment_names = [
        ('Голова', 'Голова'),
        ('Туловище', 'Туловище'),
        ('Правое плечо', 'Правое плечо'),
        ('Левое плечо', 'Левое плечо'),
        ('Правое предплечье', 'Правое предплечье'),
        ('Левое предплечье', 'Левое предплечье'),
        ('Правая кисть', 'Правая кисть (измеренная + 10 мм)'),
        ('Левая кисть', 'Левая кисть (измеренная + 10 мм)'),
        ('Правое бедро', 'Правое бедро'),
        ('Левое бедро', 'Левое бедро'),
        ('Правая голень', 'Правая голень (от колена до опоры + 10 мм)'),
        ('Левая голень', 'Левая голень (от колена до опоры + 10 мм)'),
        ('Правая стопа', 'Правая стопа'),
        ('Левая стопа', 'Левая стопа'),
    ]
    
    default_lengths = {
        'Голова': 100,
        'Туловище': 250,
        'Правое плечо': 120,
        'Левое плечо': 120,
        'Правое предплечье': 110,
        'Левое предплечье': 110,
        'Правая кисть': 80,
        'Левая кисть': 80,
        'Правое бедро': 200,
        'Левое бедро': 200,
        'Правая голень': 200,
        'Левая голень': 200,
        'Правая стопа': 50,
        'Левая стопа': 50,
    }
    
    for segment_key, segment_label in segment_names:
        user_input = input(f"   {segment_label}: ").strip()
        if user_input:
            try:
                segment_lengths[segment_key] = float(user_input)
            except ValueError:
                segment_lengths[segment_key] = default_lengths.get(segment_key, 0)
                print(f"   Ошибка ввода, использовано: {segment_lengths[segment_key]}")
        else:
            segment_lengths[segment_key] = default_lengths.get(segment_key, 0)
            print(f"   Использовано: {segment_lengths[segment_key]} мм")
    
    print("\n5. ПЛОЩАДЬ ОПОРЫ:")
    print("   Введите координаты точек площади опоры (многоугольник)")
    print("   Формат: X1 Y1, X2 Y2, X3 Y3, X4 Y4")
    print("   Или Enter для прямоугольной опоры по умолчанию\n")
    
    support_input = input("   Координаты точек опоры: ").strip()
    if support_input:
        try:
            points = support_input.split(',')
            support_area = []
            for point in points:
                x, y = map(float, point.strip().split())
                support_area.append((x, y))
        except ValueError:
            support_area = [(350, 0), (450, 0), (450, 100), (350, 100)]
    else:
        support_area = [(350, 0), (450, 0), (450, 100), (350, 100)]
        print(f"   Использована прямоугольная опора: {support_area}")
    
    # Сохранение данных
    data = {
        'body_weight': body_weight,
        'barbell_weight': barbell_weight,
        'athlete_height': athlete_height,
        'joints': joints,
        'barbell_center': barbell_center,
        'segment_lengths': segment_lengths,
        'support_area': support_area
    }
    
    with open('measurements.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print("\n" + "=" * 70)
    print("Данные сохранены в файл 'measurements.json'")
    print("=" * 70)
    
    return data

def load_measurements(filename='measurements.json'):
    """Загрузка данных измерений из файла"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Файл {filename} не найден. Запустите input_measurements() для создания.")
        return None

if __name__ == "__main__":
    data = input_measurements()
    print("\nДанные готовы к использованию в программе анализа!")


