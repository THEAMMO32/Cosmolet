"""Mission class and related objects for Cosmolet."""
import random
import pygame


class Mission:
    """Represents a space mission with goals and resources.
    
    Attributes:
        goals: List of mission objectives
        resources: Dictionary of available resources
        events: List of possible random events
        completed_goals: List of completed objectives
    """

    def __init__(self, goals=None, resources=None):
        """Initialize mission.
        
        Args:
            goals: List of mission objectives (default None)
            resources: Dictionary of resources (default None)
        """
        self.goals = goals if goals is not None else []
        self.resources = resources if resources is not None else {
            "fuel": 100,
            "oxygen": 100,
            "food": 100
        }
        self.events = [
            "asteroid_field",
            "solar_flare",
            "alien_encounter",
            "equipment_failure"
        ]
        self.completed_goals = []
        self.time_elapsed = 0

    def update(self):
        """Update mission state."""
        self.time_elapsed += 1
        
        # Gradually consume resources
        if self.time_elapsed % 60 == 0:  # Every second
            self.resources["oxygen"] -= 0.5
            self.resources["fuel"] -= 0.3
            
            # Clamp values
            for key in self.resources:
                self.resources[key] = max(0, self.resources[key])
        
        # Random event chance
        if random.random() < 0.001:  # 0.1% chance per frame
            self._trigger_event()

    def _trigger_event(self):
        """Trigger a random mission event."""
        event = random.choice(self.events)
        print(f"Event triggered: {event}")
        # Event handling would be implemented here

    def complete_goal(self, goal):
        """Mark a goal as completed.
        
        Args:
            goal: Goal to complete
        """
        if goal in self.goals and goal not in self.completed_goals:
            self.completed_goals.append(goal)

    def add_resources(self, resource_type, amount):
        """Add resources to mission.
        
        Args:
            resource_type: Type of resource
            amount: Amount to add
        """
        if resource_type in self.resources:
            self.resources[resource_type] += amount
            self.resources[resource_type] = min(100, 
                                               self.resources[resource_type])

    def is_completed(self):
        """Check if mission is completed.
        
        Returns:
            True if all goals completed, False otherwise
        """
        return len(self.completed_goals) == len(self.goals)

    def get_status(self):
        """Get mission status information.
        
        Returns:
            Dictionary with mission status
        """
        return {
            "goals": self.goals,
            "completed": self.completed_goals,
            "resources": self.resources,
            "time_elapsed": self.time_elapsed
        }


class Meteorite:
    """Represents a meteorite obstacle.
    
    Attributes:
        x: X coordinate
        y: Y coordinate
        speed: Movement speed
        size: Meteorite size
    """

    def __init__(self, x, y, speed=3):
        """Initialize meteorite.
        
        Args:
            x: Initial X position
            y: Initial Y position
            speed: Movement speed (default 3)
        """
        self.x = x
        self.y = y
        self.speed = speed
        self.size = random.randint(10, 30)

    def update(self):
        """Update meteorite position."""
        self.y += self.speed

    def draw(self, screen):
        """Draw meteorite on screen.
        
        Args:
            screen: Pygame surface to draw on
        """
        pygame.draw.circle(screen, (150, 75, 0), 
                         (int(self.x), int(self.y)), self.size)

    def check_collision(self, spaceship):
        """Check collision with spaceship.
        
        Args:
            spaceship: SpaceShip object to check against
            
        Returns:
            True if collision detected, False otherwise
        """
        ship_x, ship_y = spaceship.get_position()
        distance = ((self.x - ship_x)**2 + (self.y - ship_y)**2)**0.5
        return distance < (self.size + 20)
