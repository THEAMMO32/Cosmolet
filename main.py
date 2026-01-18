"""Cosmolet - Space Ship Simulator.

Main entry point for the game.
"""
import pygame
from spaceship import SpaceShip
from crew_member import CrewMember
from mission import Mission


class Game:
    """Main game controller."""

    def __init__(self):
        """Initialize game components."""
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Cosmolet - Space Simulator")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Initialize game objects
        self.spaceship = SpaceShip(400, 300)
        self.crew = [
            CrewMember("Pilot", health=100, skills={"piloting": 85}),
            CrewMember("Engineer", health=100, skills={"engineering": 90})
        ]
        self.mission = Mission(
            goals=["Explore sector", "Collect samples"],
            resources={"fuel": 100, "oxygen": 100}
        )
        self.meteorites = []
        self.stars = self._generate_stars()

    def _generate_stars(self):
        """Generate background stars."""
        import random
        return [(random.randint(0, 800), random.randint(0, 600)) 
                for _ in range(100)]

    def handle_events(self):
        """Process user input."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.spaceship.move(-5, 0)
        if keys[pygame.K_RIGHT]:
            self.spaceship.move(5, 0)
        if keys[pygame.K_UP]:
            self.spaceship.move(0, -5)
        if keys[pygame.K_DOWN]:
            self.spaceship.move(0, 5)
        if keys[pygame.K_SPACE]:
            self.spaceship.shoot()

    def update(self):
        """Update game state."""
        self.spaceship.update()
        self.mission.update()
        
        # Random meteorite spawn
        import random
        if random.random() < 0.02:
            from mission import Meteorite
            self.meteorites.append(
                Meteorite(random.randint(0, 800), 0)
            )
        
        # Update and check collisions for meteorites
        for meteorite in self.meteorites[:]:
            meteorite.update()
            
            # Check collision with spaceship
            if meteorite.check_collision(self.spaceship):
                self.spaceship.take_damage(10)
                self.meteorites.remove(meteorite)
                continue
            
            # Remove off-screen meteorites
            if meteorite.y > 600:
                self.meteorites.remove(meteorite)

    def render(self):
        """Render game graphics."""
        self.screen.fill((0, 0, 20))  # Dark blue space
        
        # Draw stars
        for star in self.stars:
            pygame.draw.circle(self.screen, (255, 255, 255), star, 1)
        
        # Draw spaceship
        self.spaceship.draw(self.screen)
        
        # Draw meteorites
        for meteorite in self.meteorites:
            meteorite.draw(self.screen)
        
        # Draw UI
        self._draw_ui()
        
        pygame.display.flip()

    def _draw_ui(self):
        """Draw user interface elements."""
        font = pygame.font.Font(None, 24)
        
        # Ship status
        hull_text = font.render(
            f"Hull: {int(self.spaceship.hull_integrity)}%", 
            True, (255, 255, 255)
        )
        self.screen.blit(hull_text, (10, 10))
        
        fuel_text = font.render(
            f"Fuel: {int(self.spaceship.fuel)}%", 
            True, (255, 255, 255)
        )
        self.screen.blit(fuel_text, (10, 35))
        
        # Mission resources
        oxygen_text = font.render(
            f"O2: {int(self.mission.resources['oxygen'])}%", 
            True, (255, 255, 255)
        )
        self.screen.blit(oxygen_text, (10, 60))

    def run(self):
        """Main game loop."""
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(60)
        
        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()
