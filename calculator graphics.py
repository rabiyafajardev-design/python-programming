
import pygame
import ast
import operator

pygame.init()

WIDTH, HEIGHT = 360, 550
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Calculator")

# Colors
BG = (18, 24, 38)
WHITE = (255, 255, 255)
NUMBER = (48, 60, 80)
ORANGE = (245, 158, 11)
GREEN = (34, 197, 94)
RED = (239, 68, 68)
DISPLAY = (12, 17, 29)

font = pygame.font.SysFont("Arial", 25, bold=True)
display_font = pygame.font.SysFont("Arial", 32)

expression = ""
result = ""

# Safe calculator
def calculate():
    global expression, result

    operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv
    }

    def solve(node):
        if isinstance(node, ast.Expression):
            return solve(node.body)

        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in operations:
            return operations[type(node.op)](
                solve(node.left), solve(node.right)
            )

        if isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.USub):
                return -solve(node.operand)
            if isinstance(node.op, ast.UAdd):
                return solve(node.operand)

        raise ValueError("Invalid expression")

    try:
        text = expression.replace("×", "*").replace("÷", "/")
        value = solve(ast.parse(text, mode="eval"))

        if not isinstance(value, (int, float)) or abs(value) > 1e100:
            raise ValueError

        result = str(round(value, 8))
        expression = result

    except Exception:
        result = "Error"
        expression = ""


def draw_text(text, x, y, color=WHITE, f=font):
    image = f.render(text, True, color)
    screen.blit(image, (x, y))


# Buttons
labels = [
    ["AC", "DEL", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "00", "="]
]

buttons = []

button_w = 77
button_h = 65
gap = 8
start_x = 15
start_y = 205

for row in range(5):
    for col in range(4):
        x = start_x + col * (button_w + gap)
        y = start_y + row * (button_h + gap)

        rect = pygame.Rect(x, y, button_w, button_h)
        buttons.append((rect, labels[row][col]))


def button_action(label):
    global expression, result

    if label == "AC":
        expression = ""
        result = ""

    elif label == "DEL":
        expression = expression[:-1]
        result = ""

    elif label == "=":
        calculate()

    elif label == "%":
        try:
            expression = str(float(expression) / 100)
            result = ""
        except ValueError:
            result = "Error"
            expression = ""

    else:
        expression += label
        result = ""


# Main loop
running = True
clock = pygame.time.Clock()

while running:

    screen.fill(BG)

    # Display panel
    pygame.draw.rect(
        screen, DISPLAY,
        (15, 20, 330, 155),
        border_radius=18
    )

    draw_text("MY CALCULATOR", 30, 35, (165, 180, 200))

    shown = expression if expression else "0"

    if len(shown) > 17:
        shown = shown[-17:]

    draw_text(shown, 30, 90, WHITE, display_font)

    if result:
        draw_text(result, 30, 140, GREEN if result != "Error" else RED)

    # Draw buttons
    for rect, label in buttons:

        if label == "AC":
            color = RED
        elif label == "=":
            color = GREEN
        elif label in ["DEL", "%", "÷", "×", "-", "+"]:
            color = ORANGE
        else:
            color = NUMBER

        pygame.draw.rect(
            screen, color, rect,
            border_radius=12
        )

        text = font.render(label, True, WHITE)
        text_rect = text.get_rect(center=rect.center)
        screen.blit(text, text_rect)

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                for rect, label in buttons:
                    if rect.collidepoint(event.pos):
                        button_action(label)

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                calculate()
            elif event.key == pygame.K_BACKSPACE:
                expression = expression[:-1]
            elif event.key == pygame.K_ESCAPE:
                expression = ""
                result = ""
            else:
                key_map = {
                    pygame.K_KP0: "0",
                    pygame.K_KP1: "1",
                    pygame.K_KP2: "2",
                    pygame.K_KP3: "3",
                    pygame.K_KP4: "4",
                    pygame.K_KP5: "5",
                    pygame.K_KP6: "6",
                    pygame.K_KP7: "7",
                    pygame.K_KP8: "8",
                    pygame.K_KP9: "9",
                    pygame.K_0: "0",
                    pygame.K_1: "1",
                    pygame.K_2: "2",
                    pygame.K_3: "3",
                    pygame.K_4: "4",
                    pygame.K_5: "5",
                    pygame.K_6: "6",
                    pygame.K_7: "7",
                    pygame.K_8: "8",
                    pygame.K_9: "9",
                    pygame.K_PLUS: "+",
                    pygame.K_MINUS: "-",
                    pygame.K_SLASH: "÷",
                    pygame.K_ASTERISK: "×",
                    pygame.K_PERIOD: "."
                }

                if event.key in key_map:
                    expression += key_map[event.key]

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
