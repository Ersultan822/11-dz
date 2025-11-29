import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(18, 12))

def component(name, x, y, w=4.5, h=2.2):
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3",
                         linewidth=1.5, edgecolor="black", facecolor="#FDEBD0")
    ax.add_patch(box)
    ax.text(x + w/2, y + h/2, name, ha="center", va="center",
            fontsize=11, fontweight="bold")
    return (x, y, w, h)

def connect(c1, c2, label=""):
    (x1, y1, w1, h1) = c1
    (x2, y2, w2, h2) = c2
    start = (x1 + w1/2, y1)
    end = (x2 + w2/2, y2 + h2)
    arrow = FancyArrowPatch(start, end, arrowstyle="->",
                            mutation_scale=18, linewidth=1.4, color='black')
    ax.add_patch(arrow)
    if label:
        ax.text((start[0]+end[0])/2, (start[1]+end[1])/2+0.1, label,
                fontsize=10, ha="center", va="bottom", backgroundcolor="white")

frontend = component("Frontend\n(Web + Mobile UI)", 0, 9)
backend = component("Backend\n(Service Layer)", 8, 9)
db = component("Database", 16, 9)
warehouse = component("Warehouse Management\nModule", 8, 6)
route = component("Route Optimization\nModule", 16, 6)
courier = component("Courier Integration\nModule", 0, 6)
notification = component("Notification System", 8, 3)
analytics = component("Analytics System", 16, 3)
external_courier = component("External Courier\nServices API", 0, 3)
payment_api = component("External Payment\nAPI", 16, 0)
returns_module = component("Returns Management\nModule", 8, 0)
monitoring = component("Monitoring & Logging\nSubsystem", 0, 0)

connect(frontend, backend, "REST API / WebSocket")
connect(backend, db, "SQL / ORM")
connect(backend, warehouse, "Inventory API")
connect(backend, route, "Route API")
connect(backend, courier, "Courier API")
connect(backend, notification, "Trigger notifications")
connect(backend, analytics, "Report API")
connect(courier, external_courier, "Webhook / REST")
connect(backend, payment_api, "Payment API")
connect(backend, returns_module, "Return processing")
connect(backend, monitoring, "Logs / Metrics")

ax.set_xlim(-2, 20)
ax.set_ylim(-1, 12)
ax.axis("off")
plt.title("Complete Logistics & Delivery System — UML Component Diagram", fontsize=16, fontweight="bold")
plt.show()
