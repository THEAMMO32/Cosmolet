"""SpaceShip class for the Cosmolet simulator."""
import pygame
import math


class SpaceShip:
    """Represents a controllable spaceship.
    
    Attributes:
        x: X coordinate position
        y: Y coordinate position
        fuel: Fuel level (0-100)
        hull_integrity: Hull condition (0-100)
        speed: Current speed
        projectiles: List of active projectiles
    """

    def __init__(self, x, y):
        """Initialize spaceship.
        
        Args:
            x: Initial X position
            y: Initial Y position
        """
        self.x = x
        self.y = y
        self.fuel = 100.0
        self.hull_integrity = 100.0
        self.speed = 0
        self.angle = 0
        self.projectiles = []
        self.width = 30
        self.height = 40

    def move(self, dx, dy):
        """Move spaceship by delta values.
        
        Args:
            dx: Change in X position
            dy: Change in Y position
        """
        if self.fuel > 0:
            # Boundary checking
            new_x = self.x + dx
            new_y = self.y + dy
            
            if 0 <= new_x <= 800:
                self.x = new_x
            if 0 <= new_y <= 600:
                self.y = new_y
            
            # Consume fuel based on movement
            fuel_consumed = (abs(dx) * 0.1 + abs(dy) * 0.1)
            self.fuel = max(0.0, self.fuel - fuel_consumed)
            
            self.speed = math.sqrt(dx**2 + dy**2)

    def shoot(self):
        """Fire a projectile."""
        if len(self.projectiles) < 5:  # Max 5 projectiles
            projectile = Projectile(self.x, self.y, self.angle)
            self.projectiles.append(projectile)

    def update(self):
        """Update spaceship state."""
        # Update projectiles
        for projectile in self.projectiles[:]:
            projectile.update()
            if projectile.is_off_screen():
                self.projectiles.remove(projectile)

    def draw(self, screen):
        """Draw spaceship on screen.
        
        Args:
            screen: Pygame surface to draw on
        """
        # Simple triangle representation
        points = [
            (self.x, self.y - 20),  # Top
            (self.x - 15, self.y + 20),  # Bottom left
            (self.x + 15, self.y + 20)  # Bottom right
        ]
        pygame.draw.polygon(screen, (0, 200, 255), points)
        
        # Draw projectiles
        for projectile in self.projectiles:
            projectile.draw(screen)

    def take_damage(self, amount):
        """Reduce hull integrity.
        
        Args:
            amount: Damage amount
        """
        self.hull_integrity = max(0.0, self.hull_integrity - amount)

    def get_position(self):
        """Get current position.
        
        Returns:
            Tuple of (x, y) coordinates
        """
        return (self.x, self.y)


class Projectile:
    """Represents a projectile fired from spaceship."""

    def __init__(self, x, y, angle):
        """Initialize projectile.
        
        Args:
            x: Starting X position
            y: Starting Y position
            angle: Direction angle
        """
        self.x = x
        self.y = y
        self.angle = angle
        self.speed = 10

    def update(self):
        """Update projectile position."""
        self.y -= self.speed  # Move upward

    def draw(self, screen):
        """Draw projectile.
        
        Args:
            screen: Pygame surface to draw on
        """
        pygame.draw.circle(screen, (255, 255, 0), (int(self.x), int(self.y)), 3)

    def is_off_screen(self):
        """Check if projectile is off screen.
        
        Returns:
            True if off screen, False otherwise
        """
        return self.y < 0 or self.y > 600 or self.x < 0 or self.x > 800
