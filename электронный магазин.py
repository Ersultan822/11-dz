import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import matplotlib.lines as mlines

# Функция: UML блок салу
def draw_class(ax, xy, class_name, attrs, methods, is_abstract=False):
    x, y = xy
    width = 3.5
    height = 0.5 + 0.25*len(attrs) + 0.25*len(methods)

    # Сыртқы рамка
    ax.add_patch(Rectangle((x, y - height), width, height,
                           fill=False, linewidth=1.5))

    # Тақырып бөлігі
    ax.add_patch(Rectangle((x, y - 0.5), width, 0.5,
                           fill=True, color="#e6e6e6", linewidth=1.5))

    # Класс атауы
    style = "italic" if is_abstract else "normal"
    ax.text(x + width/2, y - 0.25, class_name,
            ha="center", va="center", fontsize=10, fontstyle=style)

    # Атрибуттар
    for i, at in enumerate(attrs):
        ax.text(x + 0.1, y - 0.75 - i*0.25, at, ha="left", va="center", fontsize=8)

    # Әдістер
    for j, mt in enumerate(methods):
        ax.text(x + 0.1, y - 0.75 - len(attrs)*0.25 - j*0.25 - 0.25,
                mt, ha="left", va="center", fontsize=8)

# Диаграмма құру
fig, ax = plt.subplots(figsize=(16, 10))
ax.set_xlim(0, 20)
ax.set_ylim(0, 20)
ax.axis('off')

# Класстарды салу
draw_class(ax, (2, 19), "User",
           ["+ ID:int", "+ name:string", "+ email:string", "+ address:string",
            "+ phone:string", "+ role:string"],
           ["+ register()", "+ login()", "+ updateData()"])

draw_class(ax, (2, 14), "Client",
           ["+ loyaltyPoints:int"], [],
           is_abstract=False)

draw_class(ax, (2, 10), "Admin",
           [], ["+ logAction()"])

draw_class(ax, (7, 19), "Product",
           ["+ ID:int", "+ name:string", "+ description:string", "+ price:float",
            "+ stock:int", "+ category:Category"],
           ["+ create()", "+ update()", "+ delete()"])

draw_class(ax, (12, 19), "Category",
           ["+ ID:int", "+ name:string", "+ description:string"],
           [])

draw_class(ax, (7, 14), "Order",
           ["+ ID:int", "+ createdAt:Date", "+ status:string",
            "+ total:float"],
           ["+ placeOrder()", "+ cancel()", "+ pay()"])

draw_class(ax, (12, 14), "PromoCode",
           ["+ code:string", "+ discountPercent:int"],
           ["+ isValid():bool"])

draw_class(ax, (7, 9), "Payment",
           ["+ ID:int", "+ type:string", "+ amount:float",
            "+ status:string", "+ date:Date"],
           ["+ process()", "+ refund()"])

draw_class(ax, (12, 9), "Delivery",
           ["+ ID:int", "+ address:string", "+ status:string",
            "+ courier:string"],
           ["+ send()", "+ track()", "+ complete()"])

draw_class(ax, (7, 5), "Review",
           ["+ ID:int", "+ rating:int", "+ comment:string"],
           [])

draw_class(ax, (16, 14), "PaymentMethod",
           ["+ ID:int", "+ amount:float", "+ date:Date"],
           ["+ process()"],
           is_abstract=True)

draw_class(ax, (16, 11), "CardPayment",
           ["+ cardNumber:string"], [])

draw_class(ax, (16, 8), "WalletPayment",
           ["+ walletID:string"], [])

# ==========================
#     МҰРАГЕРЛІК СТРЕЛКИ
# ==========================

def inheritance(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", lw=1.5))

inheritance(3.5, 14, 3.5, 18.5)  # User → Client
inheritance(3.5, 10, 3.5, 18.5)  # User → Admin
inheritance(17.7, 11, 17.7, 14)  # PaymentMethod → CardPayment
inheritance(17.7, 8, 17.7, 14)   # PaymentMethod → WalletPayment

# ==========================
#     АССОЦИАЦИЯ СЫЗЫҚТАРЫ
# ==========================

def association(p1, p2):
    ax.add_line(mlines.Line2D([p1[0], p2[0]], [p1[1], p2[1]], lw=1))

# Client → Order
association((3.5, 14), (7, 14))

# Order → Product
association((8.5, 14), (8.5, 19))

# Product → Category
association((10.5, 19), (12, 19))

# Order → Payment
association((8.5, 14), (8.5, 9))

# Order → Delivery
association((8.5, 14), (12, 9))

# Client → Review
association((3.5, 14), (7, 5))

# Product → Review
association((10.5, 19), (7, 5))

plt.title("E-Commerce UML Class Diagram", fontsize=16)
plt.show()
