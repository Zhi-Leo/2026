import pygame
import math
import random

# 初始化pygame
pygame.init()

# 屏幕设置
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Python动态爱心")

# 颜色定义
WHITE = (255, 255, 255)
BLUE = (0, 191, 255)
PURPLE = (138, 43, 226)

# 粒子类
class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.vx = random.uniform(-1, 1)
        self.vy = random.uniform(-1, 1)
        self.color = color
        self.size = random.uniform(1, 3)
        self.life = 100  # 粒子生命周期

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 1
        # 粒子受到向爱心中心的引力（简单模拟）
        center_x = width // 2
        center_y = height // 2
        dx = center_x - self.x
        dy = center_y - self.y
        distance = math.sqrt(dx**2 + dy**2)
        if distance > 0:
            self.vx += dx * 0.001
            self.vy += dy * 0.001

    def draw(self):
        # 根据生命周期改变透明度
        alpha = int(255 * (self.life / 100))
        color = (*self.color, alpha)
        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), int(self.size))

# 生成爱心坐标的函数
def generate_heart_points(scale=100, offset_x=0, offset_y=0):
    points = []
    for t in range(0, 360, 5):
        t_rad = math.radians(t)
        x = 16 * math.sin(t_rad) ** 3
        y = 13 * math.cos(t_rad) - 5 * math.cos(2 * t_rad) - 2 * math.cos(3 * t_rad) - math.cos(4 * t_rad)
        x = x * scale + offset_x
        y = -y * scale + offset_y  # 取反使爱心向上
        points.append((x, y))
    return points

# 爱心中心位置
heart_center_x = width // 2
heart_center_y = height // 2
heart_points = generate_heart_points(scale=20, offset_x=heart_center_x, offset_y=heart_center_y)

particles = []
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))

    # 生成粒子
    if random.random() < 0.5:  # 控制粒子生成频率
        # 在爱心轮廓附近生成粒子
        point = random.choice(heart_points)
        color = random.choice([BLUE, PURPLE])
        particles.append(Particle(point[0], point[1], color))

    # 更新并绘制粒子
    for particle in particles[:]:
        particle.update()
        particle.draw()
        if particle.life <= 0:
            particles.remove(particle)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()