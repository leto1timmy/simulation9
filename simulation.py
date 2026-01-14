import pygame
import random
import math
import sys

class Person:
    def __init__(self, x, y, id):
        self.x = x
        self.y = y
        self.id = id
        self.target = None
        self.target_id = None
        self.vx = 0
        self.vy = 0
        self.radius = 8
        self.color = (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))
        self.is_moving = False
        
    def choose_target(self, people):
        available_targets = [p for p in people if p.id != self.id]
        if available_targets:
            self.target = random.choice(available_targets)
            self.target_id = self.target.id
            
    def move_towards_target(self, speed=2.0):
        if self.target and self.is_moving:
            dx = self.target.x - self.x
            dy = self.target.y - self.y
            distance = math.sqrt(dx**2 + dy**2)
            
            if distance > self.radius * 2 + 5:
                self.vx = (dx / distance) * speed
                self.vy = (dy / distance) * speed
                self.x += self.vx
                self.y += self.vy
                return True
            else:
                self.vx = 0
                self.vy = 0
                self.is_moving = False
                return False
        return False
        
    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)
        pygame.draw.circle(screen, (0, 0, 0), (int(self.x), int(self.y)), self.radius, 1)
        
        if self.target:
            pygame.draw.line(screen, (100, 100, 100), 
                           (int(self.x), int(self.y)), 
                           (int(self.target.x), int(self.target.y)), 1)

class Simulation:
    def __init__(self, width=800, height=600):
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height + 100))
        pygame.display.set_caption("Symulacja Tłumu - Zagadka Społeczna")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 24)
        self.small_font = pygame.font.Font(None, 18)
        
        self.people = []
        self.num_people = 20
        self.simulation_running = False
        self.simulation_complete = False
        self.show_connections = True
        
        self.button_start = pygame.Rect(50, height + 20, 100, 30)
        self.button_reset = pygame.Rect(170, height + 20, 100, 30)
        self.button_connections = pygame.Rect(290, height + 20, 150, 30)
        self.slider_people = pygame.Rect(50, height + 70, 200, 20)
        self.slider_handle = pygame.Rect(50 + (self.num_people - 5) * 200 // 45, height + 65, 10, 30)
        
        self.dragging_slider = False
        
        self.reset_simulation()
        
    def reset_simulation(self):
        self.people = []
        self.simulation_running = False
        self.simulation_complete = False
        
        margin = 50
        for i in range(self.num_people):
            x = random.randint(margin, self.width - margin)
            y = random.randint(margin, self.height - margin)
            person = Person(x, y, i)
            self.people.append(person)
            
    def start_simulation(self):
        if not self.simulation_running:
            for person in self.people:
                person.choose_target(self.people)
                person.is_moving = True
            self.simulation_running = True
            self.simulation_complete = False
            
    def update(self):
        if self.simulation_running and not self.simulation_complete:
            anyone_moving = False
            for person in self.people:
                if person.move_towards_target():
                    anyone_moving = True
                    
            if not anyone_moving:
                self.simulation_complete = True
                
    def draw(self):
        self.screen.fill((240, 240, 240))
        
        pygame.draw.rect(self.screen, (255, 255, 255), (0, 0, self.width, self.height))
        
        if self.show_connections:
            for person in self.people:
                if person.target:
                    pygame.draw.line(self.screen, (200, 200, 200), 
                                   (int(person.x), int(person.y)), 
                                   (int(person.target.x), int(person.target.y)), 1)
        
        for person in self.people:
            person.draw(self.screen)
            
        pygame.draw.line(self.screen, (0, 0, 0), (0, self.height), (self.width, self.height), 2)
        
        self.draw_ui()
        
        if self.simulation_complete:
            text = self.font.render("Symulacja zakończona - obserwuj wzór!", True, (0, 150, 0))
            text_rect = text.get_rect(center=(self.width // 2, 30))
            self.screen.blit(text, text_rect)
        elif self.simulation_running:
            text = self.font.render("Trwa symulacja...", True, (0, 0, 150))
            text_rect = text.get_rect(center=(self.width // 2, 30))
            self.screen.blit(text, text_rect)
            
        pygame.display.flip()
        
    def draw_ui(self):
        pygame.draw.rect(self.screen, (0, 150, 0) if not self.simulation_running else (150, 150, 150), self.button_start)
        text = self.small_font.render("Start", True, (255, 255, 255))
        text_rect = text.get_rect(center=self.button_start.center)
        self.screen.blit(text, text_rect)
        
        pygame.draw.rect(self.screen, (150, 0, 0), self.button_reset)
        text = self.small_font.render("Reset", True, (255, 255, 255))
        text_rect = text.get_rect(center=self.button_reset.center)
        self.screen.blit(text, text_rect)
        
        pygame.draw.rect(self.screen, (0, 0, 150) if self.show_connections else (150, 150, 150), self.button_connections)
        text = self.small_font.render("Połączenia: " + ("ON" if self.show_connections else "OFF"), True, (255, 255, 255))
        text_rect = text.get_rect(center=self.button_connections.center)
        self.screen.blit(text, text_rect)
        
        pygame.draw.rect(self.screen, (200, 200, 200), self.slider_people)
        pygame.draw.rect(self.screen, (0, 0, 150), self.slider_handle)
        
        text = self.small_font.render(f"Liczba osób: {self.num_people}", True, (0, 0, 0))
        self.screen.blit(text, (270, self.height + 70))
        
        info_text = self.small_font.render("Każda osoba wybiera cel i próbuje stanąć za jego plecami", True, (100, 100, 100))
        self.screen.blit(info_text, (450, self.height + 30))
        
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.button_start.collidepoint(event.pos) and not self.simulation_running:
                self.start_simulation()
            elif self.button_reset.collidepoint(event.pos):
                self.reset_simulation()
            elif self.button_connections.collidepoint(event.pos):
                self.show_connections = not self.show_connections
            elif self.slider_handle.collidepoint(event.pos):
                self.dragging_slider = True
                
        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging_slider = False
            
        elif event.type == pygame.MOUSEMOTION:
            if self.dragging_slider:
                mouse_x = event.pos[0]
                slider_x = max(50, min(250, mouse_x))
                self.slider_handle.x = slider_x - 5
                self.num_people = 5 + int((slider_x - 50) * 45 // 200)
                if not self.simulation_running:
                    self.reset_simulation()
                    
    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                else:
                    self.handle_event(event)
                    
            self.update()
            self.draw()
            self.clock.tick(60)
            
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    sim = Simulation()
    sim.run()