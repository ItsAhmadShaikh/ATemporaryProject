import pygame
import pygame.math as math

# --- Constants ---
WIDTH, HEIGHT = 800, 600
BACKGROUND_COLOR = (30, 30, 30)
CIRCLE_COLOR = (100, 200, 255)
LINE_COLOR = (200, 200, 200)
RADIUS = 30

# Physics Constants
GRAVITY = math.Vector2(0, 0.5)  # Downward force
FRICTION = 0.99                 # Air resistance (keeps it from exploding)
SPRING_K = 0.05                 # Spring stiffness (Hooke's constant)
REST_LENGTH = 200               # Length of band when not stretched

class Circle:
    def __init__(self, x, y):
        self.pos = math.Vector2(x, y)
        self.vel = math.Vector2(0, 0)
        self.dragging = False

    def update(self):
        # Only apply physics if NOT being dragged
        if not self.dragging:
            self.vel += GRAVITY
            self.vel *= FRICTION
            self.pos += self.vel

        # Screen boundary collision (bounce)
        if self.pos.y > HEIGHT - RADIUS:
            self.pos.y = HEIGHT - RADIUS
            self.vel.y *= -0.8  # Lose energy on bounce
        if self.pos.x > WIDTH - RADIUS:
            self.pos.x = WIDTH - RADIUS
            self.vel.x *= -0.8
        if self.pos.x < RADIUS:
            self.pos.x = RADIUS
            self.vel.x *= -0.8

    def draw(self, surface):
        # Draw the circle
        pygame.draw.circle(surface, CIRCLE_COLOR, (int(self.pos.x), int(self.pos.y)), RADIUS)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Elastic Physics Demo")
    clock = pygame.time.Clock()

    # Create two circles
    c1 = Circle(300, 200)
    c2 = Circle(500, 200)
    circles = [c1, c2]

    running = True
    while running:
        # 1. Event Handling (Input)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = math.Vector2(event.pos)
                for c in circles:
                    # Check distance to see if we clicked a circle
                    if c.pos.distance_to(mouse_pos) < RADIUS:
                        c.dragging = True
                        c.vel = math.Vector2(0, 0) # Stop momentum when grabbing

            elif event.type == pygame.MOUSEBUTTONUP:
                for c in circles:
                    c.dragging = False

            elif event.type == pygame.MOUSEMOTION:
                mouse_pos = math.Vector2(event.pos)
                for c in circles:
                    if c.dragging:
                        c.pos = mouse_pos

        # 2. Physics Calculation (Hooke's Law)
        # Calculate vector pointing from c1 to c2
        direction = c2.pos - c1.pos
        current_dist = direction.length()
        
        if current_dist > 0: # Avoid division by zero
            # Hooke's Law: F = k * (current_length - rest_length)
            force_mag = SPRING_K * (current_dist - REST_LENGTH)
            
            # Normalize direction and apply force magnitude
            force_vec = direction.normalize() * force_mag
            
            # Apply equal and opposite forces (Newton's 3rd Law)
            if not c1.dragging:
                c1.vel += force_vec
            if not c2.dragging:
                c2.vel -= force_vec

        # Update positions
        for c in circles:
            c.update()

        # 3. Rendering
        screen.fill(BACKGROUND_COLOR)
        
        # Draw the elastic band (line)
        pygame.draw.line(screen, LINE_COLOR, c1.pos, c2.pos, 5)
        
        # Draw circles
        for c in circles:
            c.draw(screen)

        pygame.display.flip()
        clock.tick(60) # Limit to 60 FPS

    pygame.quit()

if __name__ == "__main__":
    main()