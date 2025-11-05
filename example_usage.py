"""
Пример использования программы биомеханического анализа
динамического старта в тяжелой атлетике

ВНИМАНИЕ: Необходимо ввести данные из измерений по схеме тела
(координаты суставов, длины сегментов и т.д.)
"""

from biomechanical_analysis import BiomechanicalAnalyzer, Segment
import matplotlib.pyplot as plt
import numpy as np

def main():
    """
    Основная функция для выполнения анализа
    
    ИСХОДНЫЕ ДАННЫЕ (необходимо ввести из измерений):
    - Масса тела тяжелоатлета
    - Масса штанги
    - Рост спортсмена
    - Координаты суставов (из схемы, масштаб 1:10)
    - Длины сегментов тела
    """
    
    # ============================================
    # ИСХОДНЫЕ ДАННЫЕ (измерения по схеме)
    # ============================================
    
    # Параметры спортсмена
    body_weight = 75.0  # кг (пример)
    barbell_weight = 150.0  # кг (пример)
    athlete_height = 175.0  # см (пример)
    
    # Создаем анализатор
    analyzer = BiomechanicalAnalyzer(body_weight, barbell_weight, athlete_height)
    
    # ============================================
    # ВВОД КООРДИНАТ СУСТАВОВ И ДЛИН СЕГМЕНТОВ
    # Координаты должны быть измерены со схемы (масштаб 1:10)
    # ============================================
    
    # Пример координат суставов (в мм, нужно измерить со схемы)
    # Оригинальные координаты на схеме умножаются на 10 (масштаб 1:10)
    
    joints = {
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
    
    # Длины сегментов (в мм, измерены со схемы * 10)
    segment_lengths = {
        'Голова': 100,
        'Туловище': 250,
        'Правое плечо': 120,
        'Левое плечо': 120,
        'Правое предплечье': 110,
        'Левое предплечье': 110,
        'Правая кисть': 80,  # +10 мм для согнутых пальцев
        'Левая кисть': 80,
        'Правое бедро': 200,
        'Левое бедро': 200,
        'Правая голень': 200,  # от колена до опоры + 10 мм
        'Левая голень': 200,
        'Правая стопа': 50,
        'Левая стопа': 50,
    }
    
    # Координаты штанги (измерены со схемы)
    barbell_center = (400, 650)  # пример
    
    # ============================================
    # СОЗДАНИЕ СЕГМЕНТОВ ТЕЛА
    # ============================================
    
    # Голова
    head = Segment(
        name='Голова',
        relative_weight_percent=7,
        absolute_weight=None,
        length=segment_lengths['Голова'],
        k_coefficient=None,
        proximal_joint=(joints['голова_верх'][0], joints['голова_верх'][1]),
        distal_joint=(joints['шея'][0], joints['шея'][1])
    )
    # ЦТ головы определяется по анатомическим ориентирам (примерно 50% длины)
    head.com_distance = segment_lengths['Голова'] * 0.5
    head.x_coord = joints['голова_верх'][0]
    head.y_coord = joints['голова_верх'][1] - head.com_distance
    analyzer.add_segment(head)
    
    # Туловище
    torso = Segment(
        name='Туловище',
        relative_weight_percent=43,
        absolute_weight=None,
        length=segment_lengths['Туловище'],
        k_coefficient=0.44,
        proximal_joint=(joints['шея'][0], joints['шея'][1]),
        distal_joint=(joints['таз'][0], joints['таз'][1])
    )
    torso.calculate_com_position()
    analyzer.add_segment(torso)
    
    # Правое плечо
    right_shoulder = Segment(
        name='Правое плечо',
        relative_weight_percent=3,
        absolute_weight=None,
        length=segment_lengths['Правое плечо'],
        k_coefficient=0.47,
        proximal_joint=(joints['плечо_правое'][0], joints['плечо_правое'][1]),
        distal_joint=(joints['локоть_правый'][0], joints['локоть_правый'][1])
    )
    right_shoulder.calculate_com_position()
    analyzer.add_segment(right_shoulder)
    
    # Левое плечо
    left_shoulder = Segment(
        name='Левое плечо',
        relative_weight_percent=3,
        absolute_weight=None,
        length=segment_lengths['Левое плечо'],
        k_coefficient=0.47,
        proximal_joint=(joints['плечо_левое'][0], joints['плечо_левое'][1]),
        distal_joint=(joints['локоть_левый'][0], joints['локоть_левый'][1])
    )
    left_shoulder.calculate_com_position()
    analyzer.add_segment(left_shoulder)
    
    # Правое предплечье
    right_forearm = Segment(
        name='Правое предплечье',
        relative_weight_percent=2,
        absolute_weight=None,
        length=segment_lengths['Правое предплечье'],
        k_coefficient=0.42,
        proximal_joint=(joints['локоть_правый'][0], joints['локоть_правый'][1]),
        distal_joint=(joints['кисть_правая'][0], joints['кисть_правая'][1])
    )
    right_forearm.calculate_com_position()
    analyzer.add_segment(right_forearm)
    
    # Левое предплечье
    left_forearm = Segment(
        name='Левое предплечье',
        relative_weight_percent=2,
        absolute_weight=None,
        length=segment_lengths['Левое предплечье'],
        k_coefficient=0.42,
        proximal_joint=(joints['локоть_левый'][0], joints['локоть_левый'][1]),
        distal_joint=(joints['кисть_левая'][0], joints['кисть_левая'][1])
    )
    left_forearm.calculate_com_position()
    analyzer.add_segment(left_forearm)
    
    # Правая кисть (+10 мм для согнутых пальцев)
    right_hand = Segment(
        name='Правая кисть',
        relative_weight_percent=1,
        absolute_weight=None,
        length=segment_lengths['Правая кисть'] + 10,
        k_coefficient=0.50,  # примерное значение
        proximal_joint=(joints['кисть_правая'][0], joints['кисть_правая'][1]),
        distal_joint=(joints['кисть_правая'][0] - 20, joints['кисть_правая'][1] - 20)
    )
    right_hand.calculate_com_position()
    analyzer.add_segment(right_hand)
    
    # Левая кисть
    left_hand = Segment(
        name='Левая кисть',
        relative_weight_percent=1,
        absolute_weight=None,
        length=segment_lengths['Левая кисть'] + 10,
        k_coefficient=0.50,
        proximal_joint=(joints['кисть_левая'][0], joints['кисть_левая'][1]),
        distal_joint=(joints['кисть_левая'][0] + 20, joints['кисть_левая'][1] - 20)
    )
    left_hand.calculate_com_position()
    analyzer.add_segment(left_hand)
    
    # Правое бедро
    right_thigh = Segment(
        name='Правое бедро',
        relative_weight_percent=12,
        absolute_weight=None,
        length=segment_lengths['Правое бедро'],
        k_coefficient=0.44,
        proximal_joint=(joints['бедро_правое'][0], joints['бедро_правое'][1]),
        distal_joint=(joints['колено_правое'][0], joints['колено_правое'][1])
    )
    right_thigh.calculate_com_position()
    analyzer.add_segment(right_thigh)
    
    # Левое бедро
    left_thigh = Segment(
        name='Левое бедро',
        relative_weight_percent=12,
        absolute_weight=None,
        length=segment_lengths['Левое бедро'],
        k_coefficient=0.44,
        proximal_joint=(joints['бедро_левое'][0], joints['бедро_левое'][1]),
        distal_joint=(joints['колено_левое'][0], joints['колено_левое'][1])
    )
    left_thigh.calculate_com_position()
    analyzer.add_segment(left_thigh)
    
    # Правая голень (от колена до опоры + 10 мм)
    right_shin = Segment(
        name='Правая голень',
        relative_weight_percent=5,
        absolute_weight=None,
        length=segment_lengths['Правая голень'] + 10,
        k_coefficient=0.42,
        proximal_joint=(joints['колено_правое'][0], joints['колено_правое'][1]),
        distal_joint=(joints['голеностоп_правый'][0], joints['голеностоп_правый'][1])
    )
    right_shin.calculate_com_position()
    analyzer.add_segment(right_shin)
    
    # Левая голень
    left_shin = Segment(
        name='Левая голень',
        relative_weight_percent=5,
        absolute_weight=None,
        length=segment_lengths['Левая голень'] + 10,
        k_coefficient=0.42,
        proximal_joint=(joints['колено_левое'][0], joints['колено_левое'][1]),
        distal_joint=(joints['голеностоп_левый'][0], joints['голеностоп_левый'][1])
    )
    left_shin.calculate_com_position()
    analyzer.add_segment(left_shin)
    
    # Правая стопа
    right_foot = Segment(
        name='Правая стопа',
        relative_weight_percent=2,
        absolute_weight=None,
        length=segment_lengths['Правая стопа'],
        k_coefficient=0.50,
        proximal_joint=(joints['голеностоп_правый'][0], joints['голеностоп_правый'][1]),
        distal_joint=(joints['стопа_правая'][0], joints['стопа_правая'][1])
    )
    right_foot.calculate_com_position()
    analyzer.add_segment(right_foot)
    
    # Левая стопа
    left_foot = Segment(
        name='Левая стопа',
        relative_weight_percent=2,
        absolute_weight=None,
        length=segment_lengths['Левая стопа'],
        k_coefficient=0.50,
        proximal_joint=(joints['голеностоп_левый'][0], joints['голеностоп_левый'][1]),
        distal_joint=(joints['стопа_левая'][0], joints['стопа_левая'][1])
    )
    left_foot.calculate_com_position()
    analyzer.add_segment(left_foot)
    
    # Штанга
    barbell = Segment(
        name='Штанга',
        relative_weight_percent=0,
        absolute_weight=barbell_weight,
        length=0,
        k_coefficient=None,
        x_coord=barbell_center[0],
        y_coord=barbell_center[1]
    )
    analyzer.add_segment(barbell)
    
    # ============================================
    # ВЫПОЛНЕНИЕ АНАЛИЗА
    # ============================================
    
    print("Выполнение биомеханического анализа...")
    print("=" * 60)
    
    # Этап I: Определение координат ОЦТ
    com_x, com_y = analyzer.calculate_com_coordinates()
    print(f"\nЭТАП I. Координаты ОЦТ системы:")
    print(f"  X = {com_x:.2f} мм")
    print(f"  Y = {com_y:.2f} мм")
    
    # Определение площади опоры (пример - прямоугольник)
    # Нужно измерить со схемы координаты границ стоп
    support_area = [
        (350, 0),  # левая задняя точка
        (450, 0),  # правая задняя точка
        (450, 100),  # правая передняя точка
        (350, 100)   # левая передняя точка
    ]
    
    # Этап II: Анализ устойчивости
    stability = analyzer.analyze_stability(support_area)
    print(f"\nЭТАП II. Анализ устойчивости:")
    print(f"  Тип равновесия: {stability['equilibrium_type']}")
    print(f"  Площадь опоры: {stability['support_area_size']:.2f} мм²")
    print(f"  Высота ОЦТ: {stability['com_height']:.2f} мм")
    print(f"  Проекция ОЦТ в опоре: {'Да' if stability['com_projection_inside_support'] else 'Нет'}")
    print(f"  Расстояние до края: {stability['min_distance_to_edge']:.2f} мм")
    print(f"  Степень устойчивости: {stability['stability_degree']:.1f}%")
    
    # Этап III: Моменты относительно суставов ног
    leg_joints = {
        'колено_правое': joints['колено_правое'],
        'колено_левое': joints['колено_левое'],
        'голеностоп_правый': joints['голеностоп_правый'],
        'голеностоп_левый': joints['голеностоп_левый']
    }
    moments = analyzer.calculate_moments_about_joints(leg_joints)
    print(f"\nЭТАП III. Моменты сил тяжести относительно суставов ног:")
    for joint, moment in moments.items():
        print(f"  {joint}: {moment:.2f} Н·м")
    
    # Этап IV: Определение типа пропорций
    body_proportions = analyzer.determine_body_proportions()
    print(f"\nЭТАП IV. Тип пропорций тела: {body_proportions}")
    
    # Этап V: Оценка рациональности
    rationality = analyzer.evaluate_rationality(stability, moments, body_proportions)
    print(f"\nЭТАП V. Оценка рациональности динамического старта:")
    print(f"  Балл: {rationality['score']}/100")
    print(f"  Оценка: {rationality['evaluation']}")
    if rationality['recommendations']:
        print(f"  Рекомендации:")
        for rec in rationality['recommendations']:
            print(f"    - {rec}")
    
    # Создание полного отчета
    report = analyzer.create_report(stability, moments, body_proportions, rationality)
    print("\n" + report)
    
    # Сохранение отчета в файл
    with open('biomechanical_report.txt', 'w', encoding='utf-8') as f:
        f.write(report)
    
    print("\nОтчет сохранен в файл 'biomechanical_report.txt'")
    
    # Визуализация (опционально)
    visualize_analysis(analyzer, joints, support_area, com_x, com_y)

def visualize_analysis(analyzer, joints, support_area, com_x, com_y):
    """Визуализация результатов анализа"""
    try:
        fig, ax = plt.subplots(figsize=(12, 14))
        
        # Рисуем площадь опоры
        support_x = [p[0] for p in support_area] + [support_area[0][0]]
        support_y = [p[1] for p in support_area] + [support_area[0][1]]
        ax.fill(support_x, support_y, alpha=0.3, color='gray', label='Площадь опоры')
        ax.plot(support_x, support_y, 'k-', linewidth=2)
        
        # Рисуем сегменты тела
        for segment in analyzer.segments:
            if segment.proximal_joint and segment.distal_joint:
                x_coords = [segment.proximal_joint[0], segment.distal_joint[0]]
                y_coords = [segment.proximal_joint[1], segment.distal_joint[1]]
                ax.plot(x_coords, y_coords, 'b-', linewidth=2, alpha=0.6)
                
                # ЦТ сегмента
                if segment.x_coord and segment.y_coord:
                    ax.plot(segment.x_coord, segment.y_coord, 'ro', markersize=4)
        
        # Рисуем ОЦТ системы
        ax.plot(com_x, com_y, 'r*', markersize=15, label='ОЦТ системы')
        
        # Проекция ОЦТ на опору
        ax.plot([com_x, com_x], [0, com_y], 'r--', alpha=0.5, linewidth=1)
        ax.plot(com_x, 0, 'r^', markersize=10, label='Проекция ОЦТ')
        
        ax.set_xlabel('X (мм)', fontsize=12)
        ax.set_ylabel('Y (мм)', fontsize=12)
        ax.set_title('Биомеханический анализ динамического старта', fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.legend()
        ax.set_aspect('equal')
        
        plt.tight_layout()
        plt.savefig('biomechanical_analysis_plot.png', dpi=300, bbox_inches='tight')
        print("График сохранен в файл 'biomechanical_analysis_plot.png'")
        plt.close()
    except Exception as e:
        print(f"Ошибка при создании графика: {e}")

if __name__ == "__main__":
    main()


