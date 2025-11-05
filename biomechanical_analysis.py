"""
Биомеханическое обоснование положения динамического старта при толчке в тяжелой атлетике

Программа выполняет:
1. Определение положения ОЦТ системы "тяжелоатлет — штанга"
2. Анализ устойчивости положения при динамическом старте
3. Определение моментов сил тяжести относительно суставов ног
4. Определение типа пропорций тела тяжелоатлета
5. Оценка рациональности динамического старта
"""

import numpy as np
import matplotlib.pyplot as plt
from dataclasses import dataclass
from typing import Dict, List, Tuple
import json

# Коэффициенты для определения положения ЦТ звена (относительно проксимального конца)
SEGMENT_COEFFICIENTS = {
    'Голова': None,  # Определяется по анатомическим ориентирам
    'Туловище': 0.44,
    'Правое плечо': 0.47,
    'Левое плечо': 0.47,
    'Правое предплечье': 0.42,
    'Левое предплечье': 0.42,
    'Правая кисть': None,  # +10 мм к измеренной длине
    'Левая кисть': None,  # +10 мм к измеренной длине
    'Правое бедро': 0.44,
    'Левое бедро': 0.44,
    'Правая голень': 0.42,
    'Левая голень': 0.42,
    'Правая стопа': 0.50,
    'Левая стопа': 0.50,
}

# Относительные веса сегментов тела (% от общей массы тела)
RELATIVE_WEIGHTS = {
    'Голова': 7,
    'Туловище': 43,
    'Правое плечо': 3,
    'Левое плечо': 3,
    'Правое предплечье': 2,
    'Левое предплечье': 2,
    'Правая кисть': 1,
    'Левая кисть': 1,
    'Правое бедро': 12,
    'Левое бедро': 12,
    'Правая голень': 5,
    'Левая голень': 5,
    'Правая стопа': 2,
    'Левая стопа': 2,
    'Штанга': 0,  # Будет задано отдельно
}

@dataclass
class Segment:
    """Класс для представления сегмента тела"""
    name: str
    relative_weight_percent: float
    absolute_weight: float  # в кг
    length: float  # в мм
    k_coefficient: float = None
    com_distance: float = None  # расстояние ЦТ от проксимального конца, мм
    x_coord: float = None  # горизонтальная координата ЦТ, мм
    y_coord: float = None  # вертикальная координата ЦТ, мм
    proximal_joint: Tuple[float, float] = None  # координаты проксимального сустава
    distal_joint: Tuple[float, float] = None  # координаты дистального сустава
    
    def calculate_com_position(self):
        """Вычисление положения ЦТ сегмента"""
        if self.k_coefficient is not None and self.length is not None:
            # li = Li * ki
            self.com_distance = self.length * self.k_coefficient
            
            # Если известны координаты суставов, вычисляем координаты ЦТ
            if self.proximal_joint is not None and self.distal_joint is not None:
                # Вектор от проксимального к дистальному суставу
                dx = self.distal_joint[0] - self.proximal_joint[0]
                dy = self.distal_joint[1] - self.proximal_joint[1]
                segment_length = np.sqrt(dx**2 + dy**2)
                
                if segment_length > 0:
                    # Нормализованный вектор
                    unit_x = dx / segment_length
                    unit_y = dy / segment_length
                    
                    # Положение ЦТ от проксимального сустава
                    com_distance = self.length * self.k_coefficient
                    self.x_coord = self.proximal_joint[0] + unit_x * com_distance
                    self.y_coord = self.proximal_joint[1] + unit_y * com_distance

class BiomechanicalAnalyzer:
    """Класс для биомеханического анализа динамического старта"""
    
    def __init__(self, body_weight: float, barbell_weight: float, athlete_height: float):
        """
        Инициализация анализатора
        
        Args:
            body_weight: Масса тела тяжелоатлета (кг)
            barbell_weight: Масса штанги (кг)
            athlete_height: Рост спортсмена (см)
        """
        self.body_weight = body_weight
        self.barbell_weight = barbell_weight
        self.athlete_height = athlete_height
        self.total_weight = body_weight + barbell_weight
        self.segments: List[Segment] = []
        self.com_x = None
        self.com_y = None
        
    def add_segment(self, segment: Segment):
        """Добавление сегмента тела"""
        self.segments.append(segment)
        
    def calculate_absolute_weights(self):
        """Вычисление абсолютных весов сегментов"""
        for segment in self.segments:
            if segment.absolute_weight is None:
                if segment.name == 'Штанга':
                    segment.absolute_weight = self.barbell_weight
                else:
                    # Вычисляем из относительного веса
                    rel_weight = RELATIVE_WEIGHTS.get(segment.name, 0)
                    segment.absolute_weight = (rel_weight / 100.0) * self.body_weight
                    
    def calculate_com_coordinates(self) -> Tuple[float, float]:
        """
        Этап I: Определение координат ОЦТ системы "тяжелоатлет — штанга"
        
        Формулы:
        X = Σ(Pi * Xi) / ΣPi
        Y = Σ(Pi * Yi) / ΣPi
        
        Returns:
            Tuple[float, float]: Координаты (X, Y) ОЦТ в мм
        """
        self.calculate_absolute_weights()
        
        # Вычисляем статические моменты
        sum_px = 0.0
        sum_py = 0.0
        sum_p = 0.0
        
        for segment in self.segments:
            if segment.x_coord is not None and segment.y_coord is not None:
                px = segment.absolute_weight * segment.x_coord
                py = segment.absolute_weight * segment.y_coord
                
                sum_px += px
                sum_py += py
                sum_p += segment.absolute_weight
                
        if sum_p > 0:
            self.com_x = sum_px / sum_p
            self.com_y = sum_py / sum_p
            
        return (self.com_x, self.com_y)
    
    def analyze_stability(self, support_area: List[Tuple[float, float]]) -> Dict:
        """
        Этап II: Анализ устойчивости положения при динамическом старте
        
        Args:
            support_area: Список координат точек, определяющих площадь опоры (многоугольник)
            
        Returns:
            Dict с показателями устойчивости
        """
        if self.com_x is None or self.com_y is None:
            self.calculate_com_coordinates()
            
        # Вычисляем площадь опоры
        support_area_size = self._calculate_polygon_area(support_area)
        
        # Проверяем, находится ли проекция ОЦТ в пределах площади опоры
        com_projection = (self.com_x, 0)  # Проекция на горизонтальную плоскость
        is_inside_support = self._point_in_polygon(com_projection, support_area)
        
        # Расстояние от проекции ОЦТ до края площади опоры
        min_distance_to_edge = self._min_distance_to_polygon_edge(com_projection, support_area)
        
        # Высота расположения ОЦТ над опорой
        com_height = self.com_y
        
        # Определение типа равновесия
        equilibrium_type = self._determine_equilibrium_type()
        
        # Степень устойчивости
        stability_degree = self._calculate_stability_degree(
            support_area_size, com_height, min_distance_to_edge
        )
        
        return {
            'equilibrium_type': equilibrium_type,
            'support_area_size': support_area_size,
            'com_height': com_height,
            'com_projection_inside_support': is_inside_support,
            'min_distance_to_edge': min_distance_to_edge,
            'stability_degree': stability_degree,
            'stability_factors': {
                'support_area': support_area_size,
                'com_height': com_height,
                'distance_to_edge': min_distance_to_edge
            }
        }
    
    def calculate_moments_about_joints(self, joints: Dict[str, Tuple[float, float]]) -> Dict:
        """
        Этап III: Определение моментов сил тяжести относительно суставов ног
        
        Args:
            joints: Словарь с координатами суставов ног
                   {'колено_правое': (x, y), 'колено_левое': (x, y), 
                    'голеностоп_правый': (x, y), 'голеностоп_левый': (x, y)}
        
        Returns:
            Dict с моментами относительно каждого сустава
        """
        moments = {}
        
        for joint_name, joint_coords in joints.items():
            moment = 0.0
            for segment in self.segments:
                if segment.x_coord is not None and segment.y_coord is not None:
                    # Расстояние от сустава до ЦТ сегмента
                    dx = segment.x_coord - joint_coords[0]
                    dy = segment.y_coord - joint_coords[1]
                    distance = np.sqrt(dx**2 + dy**2)
                    
                    # Момент силы тяжести: M = F * d
                    # F = m * g, но для упрощения используем вес
                    # Момент = вес * расстояние (в Н*м, если вес в кг, расстояние в м)
                    force = segment.absolute_weight * 9.81  # Н
                    distance_m = distance / 1000.0  # переводим мм в м
                    moment_component = force * distance_m
                    
                    # Учитываем направление (угол)
                    angle = np.arctan2(dy, dx)
                    moment += moment_component * np.sin(angle)
                    
            moments[joint_name] = moment
            
        return moments
    
    def determine_body_proportions(self) -> str:
        """
        Этап IV: Определение типа пропорций тела тяжелоатлета
        
        Returns:
            str: Тип пропорций ('мезоморфный', 'брахиморфный', 'долихоморфный')
        """
        # Для определения пропорций используем соотношение длин сегментов
        # Брахиморфный: короткие конечности, длинное туловище
        # Долихоморфный: длинные конечности, короткое туловище
        # Мезоморфный: средние пропорции
        
        torso_length = None
        leg_length = None
        
        for segment in self.segments:
            if 'Туловище' in segment.name:
                torso_length = segment.length
            elif 'бедро' in segment.name.lower() or 'голень' in segment.name.lower():
                if leg_length is None:
                    leg_length = 0
                leg_length += segment.length
        
        if torso_length and leg_length:
            ratio = leg_length / torso_length
            
            if ratio < 1.5:
                return 'брахиморфный'
            elif ratio > 2.0:
                return 'долихоморфный'
            else:
                return 'мезоморфный'
        
        return 'не определен'
    
    def evaluate_rationality(self, stability_analysis: Dict, 
                           moments: Dict, body_proportions: str) -> Dict:
        """
        Этап V: Оценка рациональности динамического старта
        
        Args:
            stability_analysis: Результаты анализа устойчивости
            moments: Моменты относительно суставов
            body_proportions: Тип пропорций тела
        
        Returns:
            Dict с оценкой рациональности
        """
        rationality_score = 0
        recommendations = []
        
        # Критерии оценки:
        # 1. Проекция ОЦТ в пределах площади опоры
        if stability_analysis['com_projection_inside_support']:
            rationality_score += 30
        else:
            recommendations.append("Проекция ОЦТ выходит за пределы площади опоры - требуется коррекция позы")
        
        # 2. Высота ОЦТ (чем ниже, тем устойчивее)
        if stability_analysis['com_height'] < 500:  # мм
            rationality_score += 20
        elif stability_analysis['com_height'] < 700:
            rationality_score += 10
        else:
            recommendations.append("Высота ОЦТ слишком велика - снижает устойчивость")
        
        # 3. Расстояние от края опоры
        if stability_analysis['min_distance_to_edge'] > 50:  # мм
            rationality_score += 20
        elif stability_analysis['min_distance_to_edge'] > 20:
            rationality_score += 10
        else:
            recommendations.append("Проекция ОЦТ слишком близко к краю опоры")
        
        # 4. Моменты относительно суставов (должны быть сбалансированы)
        moment_values = list(moments.values())
        if moment_values:
            max_moment = max(abs(m) for m in moment_values)
            if max_moment < 100:  # Н*м
                rationality_score += 15
            elif max_moment < 200:
                rationality_score += 10
            else:
                recommendations.append("Моменты в суставах слишком велики - риск травмы")
        
        # 5. Соответствие пропорций тела
        if body_proportions == 'мезоморфный':
            rationality_score += 15
        else:
            recommendations.append(f"Пропорции тела ({body_proportions}) требуют индивидуальной коррекции техники")
        
        # Определение общей оценки
        if rationality_score >= 80:
            evaluation = "отличная"
        elif rationality_score >= 60:
            evaluation = "хорошая"
        elif rationality_score >= 40:
            evaluation = "удовлетворительная"
        else:
            evaluation = "требует улучшения"
        
        return {
            'score': rationality_score,
            'evaluation': evaluation,
            'recommendations': recommendations,
            'details': {
                'stability': stability_analysis,
                'moments': moments,
                'body_proportions': body_proportions,
                'com_coordinates': (self.com_x, self.com_y)
            }
        }
    
    def _calculate_polygon_area(self, vertices: List[Tuple[float, float]]) -> float:
        """Вычисление площади многоугольника по формуле Гаусса"""
        n = len(vertices)
        area = 0.0
        for i in range(n):
            j = (i + 1) % n
            area += vertices[i][0] * vertices[j][1]
            area -= vertices[j][0] * vertices[i][1]
        return abs(area) / 2.0
    
    def _point_in_polygon(self, point: Tuple[float, float], 
                         vertices: List[Tuple[float, float]]) -> bool:
        """Проверка, находится ли точка внутри многоугольника (метод лучей)"""
        x, y = point
        n = len(vertices)
        inside = False
        
        p1x, p1y = vertices[0]
        for i in range(1, n + 1):
            p2x, p2y = vertices[i % n]
            if y > min(p1y, p2y):
                if y <= max(p1y, p2y):
                    if x <= max(p1x, p2x):
                        if p1y != p2y:
                            xinters = (y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x
                        if p1x == p2x or x <= xinters:
                            inside = not inside
            p1x, p1y = p2x, p2y
            
        return inside
    
    def _min_distance_to_polygon_edge(self, point: Tuple[float, float],
                                     vertices: List[Tuple[float, float]]) -> float:
        """Минимальное расстояние от точки до края многоугольника"""
        min_dist = float('inf')
        n = len(vertices)
        
        for i in range(n):
            p1 = vertices[i]
            p2 = vertices[(i + 1) % n]
            
            # Расстояние от точки до отрезка
            dist = self._point_to_line_distance(point, p1, p2)
            min_dist = min(min_dist, dist)
            
        return min_dist
    
    def _point_to_line_distance(self, point: Tuple[float, float],
                                line_start: Tuple[float, float],
                                line_end: Tuple[float, float]) -> float:
        """Расстояние от точки до отрезка"""
        px, py = point
        x1, y1 = line_start
        x2, y2 = line_end
        
        # Вектор отрезка
        dx = x2 - x1
        dy = y2 - y1
        
        if dx == 0 and dy == 0:
            return np.sqrt((px - x1)**2 + (py - y1)**2)
        
        # Параметр проекции
        t = max(0, min(1, ((px - x1) * dx + (py - y1) * dy) / (dx**2 + dy**2)))
        
        # Ближайшая точка на отрезке
        proj_x = x1 + t * dx
        proj_y = y1 + t * dy
        
        return np.sqrt((px - proj_x)**2 + (py - proj_y)**2)
    
    def _determine_equilibrium_type(self) -> str:
        """Определение типа равновесия"""
        # Для динамического старта характерно ограниченно-устойчивое равновесие
        return "ограниченно-устойчивое"
    
    def _calculate_stability_degree(self, support_area: float, 
                                   com_height: float, 
                                   distance_to_edge: float) -> float:
        """Вычисление степени устойчивости"""
        # Нормализованные показатели
        area_factor = min(support_area / 10000.0, 1.0)  # нормализация площади
        height_factor = max(0, 1.0 - com_height / 1000.0)  # чем ниже ОЦТ, тем лучше
        distance_factor = min(distance_to_edge / 100.0, 1.0)  # нормализация расстояния
        
        stability = (area_factor * 0.4 + height_factor * 0.4 + distance_factor * 0.2) * 100
        return stability
    
    def create_report(self, stability_analysis: Dict, moments: Dict,
                     body_proportions: str, rationality: Dict) -> str:
        """Создание текстового отчета"""
        report = """
═══════════════════════════════════════════════════════════════
БИОМЕХАНИЧЕСКОЕ ОБОСНОВАНИЕ ПОЛОЖЕНИЯ ДИНАМИЧЕСКОГО СТАРТА
ПРИ ТОЛЧКЕ В ТЯЖЕЛОЙ АТЛЕТИКЕ
═══════════════════════════════════════════════════════════════

ИСХОДНЫЕ ДАННЫЕ:
- Масса тела спортсмена: {body_weight} кг
- Масса штанги: {barbell_weight} кг
- Общая масса системы: {total_weight} кг
- Рост спортсмена: {height} см

ЭТАП I. ОПРЕДЕЛЕНИЕ ПОЛОЖЕНИЯ ОЦТ СИСТЕМЫ:
Координаты ОЦТ: X = {com_x:.2f} мм, Y = {com_y:.2f} мм

ЭТАП II. АНАЛИЗ УСТОЙЧИВОСТИ ПОЛОЖЕНИЯ:
Тип равновесия: {equilibrium_type}
Площадь опоры: {support_area:.2f} мм²
Высота ОЦТ над опорой: {com_height:.2f} мм
Проекция ОЦТ в пределах опоры: {inside_support}
Минимальное расстояние до края опоры: {min_dist:.2f} мм
Степень устойчивости: {stability_degree:.1f}%

ЭТАП III. МОМЕНТЫ СИЛ ТЯЖЕСТИ ОТНОСИТЕЛЬНО СУСТАВОВ НОГ:
{moments_str}

ЭТАП IV. ТИП ПРОПОРЦИЙ ТЕЛА:
{body_proportions}

ЭТАП V. ОЦЕНКА РАЦИОНАЛЬНОСТИ ДИНАМИЧЕСКОГО СТАРТА:
Оценка: {rationality_eval} (балл: {rationality_score}/100)

РЕКОМЕНДАЦИИ:
{recommendations}

═══════════════════════════════════════════════════════════════
        """.format(
            body_weight=self.body_weight,
            barbell_weight=self.barbell_weight,
            total_weight=self.total_weight,
            height=self.athlete_height,
            com_x=self.com_x or 0,
            com_y=self.com_y or 0,
            equilibrium_type=stability_analysis.get('equilibrium_type', 'не определен'),
            support_area=stability_analysis.get('support_area_size', 0),
            com_height=stability_analysis.get('com_height', 0),
            inside_support='Да' if stability_analysis.get('com_projection_inside_support') else 'Нет',
            min_dist=stability_analysis.get('min_distance_to_edge', 0),
            stability_degree=stability_analysis.get('stability_degree', 0),
            moments_str='\n'.join([f"  {joint}: {moment:.2f} Н·м" 
                                  for joint, moment in moments.items()]),
            body_proportions=body_proportions,
            rationality_eval=rationality.get('evaluation', 'не определена'),
            rationality_score=rationality.get('score', 0),
            recommendations='\n'.join(rationality.get('recommendations', ['Нет рекомендаций'])) 
                          if rationality.get('recommendations') else 'Нет рекомендаций'
        )
        
        return report


