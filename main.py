#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Главный скрипт для выполнения биомеханического анализа
динамического старта в тяжелой атлетике
"""

from biomechanical_analysis import BiomechanicalAnalyzer, Segment
from input_data_helper import input_measurements, load_measurements
import sys

def create_segments_from_data(data, analyzer):
    """Создание сегментов тела из данных измерений"""
    joints = data['joints']
    segment_lengths = data['segment_lengths']
    barbell_weight = data['barbell_weight']
    barbell_center = data['barbell_center']
    body_weight = data['body_weight']
    
    # Голова
    head = Segment(
        name='Голова',
        relative_weight_percent=7,
        absolute_weight=None,
        length=segment_lengths.get('Голова', 100),
        k_coefficient=None,
        proximal_joint=joints.get('голова_верх', (400, 900)),
        distal_joint=joints.get('шея', (400, 850))
    )
    head.com_distance = segment_lengths.get('Голова', 100) * 0.5
    head.x_coord = joints.get('голова_верх', (400, 900))[0]
    head.y_coord = joints.get('голова_верх', (400, 900))[1] - head.com_distance
    analyzer.add_segment(head)
    
    # Туловище
    torso = Segment(
        name='Туловище',
        relative_weight_percent=43,
        absolute_weight=None,
        length=segment_lengths.get('Туловище', 250),
        k_coefficient=0.44,
        proximal_joint=joints.get('шея', (400, 850)),
        distal_joint=joints.get('таз', (400, 600))
    )
    torso.calculate_com_position()
    analyzer.add_segment(torso)
    
    # Правое плечо
    right_shoulder = Segment(
        name='Правое плечо',
        relative_weight_percent=3,
        absolute_weight=None,
        length=segment_lengths.get('Правое плечо', 120),
        k_coefficient=0.47,
        proximal_joint=joints.get('плечо_правое', (350, 800)),
        distal_joint=joints.get('локоть_правый', (300, 700))
    )
    right_shoulder.calculate_com_position()
    analyzer.add_segment(right_shoulder)
    
    # Левое плечо
    left_shoulder = Segment(
        name='Левое плечо',
        relative_weight_percent=3,
        absolute_weight=None,
        length=segment_lengths.get('Левое плечо', 120),
        k_coefficient=0.47,
        proximal_joint=joints.get('плечо_левое', (450, 800)),
        distal_joint=joints.get('локоть_левый', (500, 700))
    )
    left_shoulder.calculate_com_position()
    analyzer.add_segment(left_shoulder)
    
    # Правое предплечье
    right_forearm = Segment(
        name='Правое предплечье',
        relative_weight_percent=2,
        absolute_weight=None,
        length=segment_lengths.get('Правое предплечье', 110),
        k_coefficient=0.42,
        proximal_joint=joints.get('локоть_правый', (300, 700)),
        distal_joint=joints.get('кисть_правая', (280, 600))
    )
    right_forearm.calculate_com_position()
    analyzer.add_segment(right_forearm)
    
    # Левое предплечье
    left_forearm = Segment(
        name='Левое предплечье',
        relative_weight_percent=2,
        absolute_weight=None,
        length=segment_lengths.get('Левое предплечье', 110),
        k_coefficient=0.42,
        proximal_joint=joints.get('локоть_левый', (500, 700)),
        distal_joint=joints.get('кисть_левая', (520, 600))
    )
    left_forearm.calculate_com_position()
    analyzer.add_segment(left_forearm)
    
    # Правая кисть
    right_hand_length = segment_lengths.get('Правая кисть', 80) + 10
    right_hand = Segment(
        name='Правая кисть',
        relative_weight_percent=1,
        absolute_weight=None,
        length=right_hand_length,
        k_coefficient=0.50,
        proximal_joint=joints.get('кисть_правая', (280, 600)),
        distal_joint=(joints.get('кисть_правая', (280, 600))[0] - 20, 
                     joints.get('кисть_правая', (280, 600))[1] - 20)
    )
    right_hand.calculate_com_position()
    analyzer.add_segment(right_hand)
    
    # Левая кисть
    left_hand_length = segment_lengths.get('Левая кисть', 80) + 10
    left_hand = Segment(
        name='Левая кисть',
        relative_weight_percent=1,
        absolute_weight=None,
        length=left_hand_length,
        k_coefficient=0.50,
        proximal_joint=joints.get('кисть_левая', (520, 600)),
        distal_joint=(joints.get('кисть_левая', (520, 600))[0] + 20,
                     joints.get('кисть_левая', (520, 600))[1] - 20)
    )
    left_hand.calculate_com_position()
    analyzer.add_segment(left_hand)
    
    # Правое бедро
    right_thigh = Segment(
        name='Правое бедро',
        relative_weight_percent=12,
        absolute_weight=None,
        length=segment_lengths.get('Правое бедро', 200),
        k_coefficient=0.44,
        proximal_joint=joints.get('бедро_правое', (380, 500)),
        distal_joint=joints.get('колено_правое', (380, 300))
    )
    right_thigh.calculate_com_position()
    analyzer.add_segment(right_thigh)
    
    # Левое бедро
    left_thigh = Segment(
        name='Левое бедро',
        relative_weight_percent=12,
        absolute_weight=None,
        length=segment_lengths.get('Левое бедро', 200),
        k_coefficient=0.44,
        proximal_joint=joints.get('бедро_левое', (420, 500)),
        distal_joint=joints.get('колено_левое', (420, 300))
    )
    left_thigh.calculate_com_position()
    analyzer.add_segment(left_thigh)
    
    # Правая голень
    right_shin_length = segment_lengths.get('Правая голень', 200) + 10
    right_shin = Segment(
        name='Правая голень',
        relative_weight_percent=5,
        absolute_weight=None,
        length=right_shin_length,
        k_coefficient=0.42,
        proximal_joint=joints.get('колено_правое', (380, 300)),
        distal_joint=joints.get('голеностоп_правый', (380, 100))
    )
    right_shin.calculate_com_position()
    analyzer.add_segment(right_shin)
    
    # Левая голень
    left_shin_length = segment_lengths.get('Левая голень', 200) + 10
    left_shin = Segment(
        name='Левая голень',
        relative_weight_percent=5,
        absolute_weight=None,
        length=left_shin_length,
        k_coefficient=0.42,
        proximal_joint=joints.get('колено_левое', (420, 300)),
        distal_joint=joints.get('голеностоп_левый', (420, 100))
    )
    left_shin.calculate_com_position()
    analyzer.add_segment(left_shin)
    
    # Правая стопа
    right_foot = Segment(
        name='Правая стопа',
        relative_weight_percent=2,
        absolute_weight=None,
        length=segment_lengths.get('Правая стопа', 50),
        k_coefficient=0.50,
        proximal_joint=joints.get('голеностоп_правый', (380, 100)),
        distal_joint=joints.get('стопа_правая', (380, 50))
    )
    right_foot.calculate_com_position()
    analyzer.add_segment(right_foot)
    
    # Левая стопа
    left_foot = Segment(
        name='Левая стопа',
        relative_weight_percent=2,
        absolute_weight=None,
        length=segment_lengths.get('Левая стопа', 50),
        k_coefficient=0.50,
        proximal_joint=joints.get('голеностоп_левый', (420, 100)),
        distal_joint=joints.get('стопа_левая', (420, 50))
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

def run_analysis(data):
    """Выполнение полного анализа"""
    analyzer = BiomechanicalAnalyzer(
        data['body_weight'],
        data['barbell_weight'],
        data['athlete_height']
    )
    
    # Создаем сегменты
    create_segments_from_data(data, analyzer)
    
    print("\n" + "=" * 70)
    print("ВЫПОЛНЕНИЕ БИОМЕХАНИЧЕСКОГО АНАЛИЗА")
    print("=" * 70)
    
    # Этап I: Определение координат ОЦТ
    print("\n[ЭТАП I] Определение положения ОЦТ системы...")
    com_x, com_y = analyzer.calculate_com_coordinates()
    print(f"✓ Координаты ОЦТ: X = {com_x:.2f} мм, Y = {com_y:.2f} мм")
    
    # Этап II: Анализ устойчивости
    print("\n[ЭТАП II] Анализ устойчивости положения...")
    support_area = data['support_area']
    stability = analyzer.analyze_stability(support_area)
    print(f"✓ Тип равновесия: {stability['equilibrium_type']}")
    print(f"✓ Площадь опоры: {stability['support_area_size']:.2f} мм²")
    print(f"✓ Высота ОЦТ: {stability['com_height']:.2f} мм")
    print(f"✓ Проекция ОЦТ в опоре: {'Да' if stability['com_projection_inside_support'] else 'Нет'}")
    print(f"✓ Расстояние до края: {stability['min_distance_to_edge']:.2f} мм")
    print(f"✓ Степень устойчивости: {stability['stability_degree']:.1f}%")
    
    # Этап III: Моменты относительно суставов
    print("\n[ЭТАП III] Определение моментов сил тяжести...")
    leg_joints = {
        'колено_правое': data['joints'].get('колено_правое', (380, 300)),
        'колено_левое': data['joints'].get('колено_левое', (420, 300)),
        'голеностоп_правый': data['joints'].get('голеностоп_правый', (380, 100)),
        'голеностоп_левый': data['joints'].get('голеностоп_левый', (420, 100))
    }
    moments = analyzer.calculate_moments_about_joints(leg_joints)
    for joint, moment in moments.items():
        print(f"✓ {joint}: {moment:.2f} Н·м")
    
    # Этап IV: Тип пропорций
    print("\n[ЭТАП IV] Определение типа пропорций тела...")
    body_proportions = analyzer.determine_body_proportions()
    print(f"✓ Тип пропорций: {body_proportions}")
    
    # Этап V: Оценка рациональности
    print("\n[ЭТАП V] Оценка рациональности динамического старта...")
    rationality = analyzer.evaluate_rationality(stability, moments, body_proportions)
    print(f"✓ Балл: {rationality['score']}/100")
    print(f"✓ Оценка: {rationality['evaluation']}")
    
    # Создание отчета
    report = analyzer.create_report(stability, moments, body_proportions, rationality)
    
    # Сохранение отчета
    with open('biomechanical_report.txt', 'w', encoding='utf-8') as f:
        f.write(report)
    
    print("\n" + "=" * 70)
    print("АНАЛИЗ ЗАВЕРШЕН")
    print("=" * 70)
    print("\nРезультаты сохранены в файл 'biomechanical_report.txt'")
    print("\nПолный отчет:")
    print(report)
    
    # Визуализация
    try:
        visualize_analysis(analyzer, data['joints'], support_area, com_x, com_y)
        print("\nГрафик сохранен в файл 'biomechanical_analysis_plot.png'")
    except Exception as e:
        print(f"\nНе удалось создать график: {e}")

def visualize_analysis(analyzer, joints, support_area, com_x, com_y):
    """Визуализация результатов"""
    import matplotlib.pyplot as plt
    import numpy as np
    
    fig, ax = plt.subplots(figsize=(12, 14))
    
    # Площадь опоры
    support_x = [p[0] for p in support_area] + [support_area[0][0]]
    support_y = [p[1] for p in support_area] + [support_area[0][1]]
    ax.fill(support_x, support_y, alpha=0.3, color='gray', label='Площадь опоры')
    ax.plot(support_x, support_y, 'k-', linewidth=2)
    
    # Сегменты тела
    for segment in analyzer.segments:
        if segment.proximal_joint and segment.distal_joint:
            x_coords = [segment.proximal_joint[0], segment.distal_joint[0]]
            y_coords = [segment.proximal_joint[1], segment.distal_joint[1]]
            ax.plot(x_coords, y_coords, 'b-', linewidth=2, alpha=0.6)
            
            if segment.x_coord and segment.y_coord:
                ax.plot(segment.x_coord, segment.y_coord, 'ro', markersize=4)
    
    # ОЦТ системы
    ax.plot(com_x, com_y, 'r*', markersize=15, label='ОЦТ системы')
    
    # Проекция ОЦТ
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
    plt.close()

def main():
    """Главная функция"""
    print("=" * 70)
    print("БИОМЕХАНИЧЕСКОЕ ОБОСНОВАНИЕ ПОЛОЖЕНИЯ ДИНАМИЧЕСКОГО СТАРТА")
    print("ПРИ ТОЛЧКЕ В ТЯЖЕЛОЙ АТЛЕТИКЕ")
    print("=" * 70)
    
    # Проверяем наличие сохраненных данных
    data = load_measurements()
    
    if data is None:
        print("\nДанные измерений не найдены.")
        response = input("Хотите ввести данные сейчас? (y/n): ").strip().lower()
        if response == 'y':
            data = input_measurements()
        else:
            print("Используйте input_data_helper.py для ввода данных или example_usage.py для примера.")
            sys.exit(0)
    
    # Выполняем анализ
    run_analysis(data)

if __name__ == "__main__":
    main()


