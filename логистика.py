import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(18, 10))
ax.set_xlim(0, 18)
ax.set_ylim(0, 12)
ax.axis('off')
ax.set_facecolor('#f0f0f0')

# Функция для рисования компонента с красивой рамкой
def draw_component(x, y, width, height, name, color='#a3d2ca'):
    bbox = FancyBboxPatch((x, y), width, height,
                          boxstyle="round,pad=0.3,rounding_size=0.2",
                          linewidth=2, edgecolor='#056676', facecolor=color)
    ax.add_patch(bbox)
    ax.text(x + width/2, y + height/2, f"{name}", fontsize=11, ha='center', va='center', fontweight='bold')

# Рисуем компоненты
draw_component(1, 9, 4, 2, 'Frontend', '#ffd6a5')
draw_component(7, 9, 4, 2, 'Backend', '#ffd6a5')
draw_component(13, 9, 4, 2, 'Route Optimization', '#ffd6a5')
draw_component(7, 6, 4, 2, 'Database', '#caffbf')
draw_component(1, 6, 4, 2, 'Warehouse Module', '#caffbf')
draw_component(13, 6, 4, 2, 'Courier Integration', '#caffbf')
draw_component(7, 3, 4, 2, 'Notification System', '#9bf6ff')
draw_component(13, 3, 4, 2, 'Analytics System', '#9bf6ff')
draw_component(1, 3, 4, 2, 'Returns Module', '#9bf6ff')

# Функция для стрелок между компонентами
def draw_arrow(start, end, text=''):
    x1, y1 = start
    x2, y2 = end
    arrow = FancyArrowPatch((x1, y1), (x2, y2),
                            arrowstyle='-|>', mutation_scale=20, linewidth=2, color='#056676')
    ax.add_patch(arrow)
    if text:
        ax.text((x1+x2)/2, (y1+y2)/2 + 0.2, text, fontsize=10, ha='center', va='bottom', color='#056676')

# Координаты стрелок (центры компонентов)
coords = {
    'Frontend': (3, 10),
    'Backend': (9, 10),
    'Route Optimization': (15, 10),
    'Database': (9, 7),
    'Warehouse Module': (3, 7),
    'Courier Integration': (15, 7),
    'Notification System': (9, 4),
    'Analytics System': (15, 4),
    'Returns Module': (3, 4)
}

# Рисуем связи
draw_arrow(coords['Frontend'], coords['Backend'], 'REST API / WebSocket')
draw_arrow(coords['Backend'], coords['Database'], 'SQL / Data queries')
draw_arrow(coords['Backend'], coords['Route Optimization'], 'Route requests')
draw_arrow(coords['Backend'], coords['Courier Integration'], 'Delivery updates')
draw_arrow(coords['Backend'], coords['Notification System'], 'Send notifications')
draw_arrow(coords['Backend'], coords['Analytics System'], 'Reporting data')
draw_arrow(coords['Warehouse Module'], coords['Backend'], 'Stock updates')
draw_arrow(coords['Returns Module'], coords['Backend'], 'Return processing')

plt.title("Logistics Management System - UML Component Diagram", fontsize=16, fontweight='bold')
plt.show()
