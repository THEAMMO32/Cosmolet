"""CrewMember class for managing crew in Cosmolet."""


class CrewMember:
    """Represents a crew member on the spaceship.
    
    Attributes:
        role: Crew member's role (pilot, engineer, etc.)
        health: Current health (0-100)
        skills: Dictionary of skill levels
    """

    def __init__(self, role, health=100, skills=None):
        """Initialize crew member.
        
        Args:
            role: Role name (pilot, engineer, scientist, etc.)
            health: Initial health level (default 100)
            skills: Dictionary of skills and their levels (default None)
        """
        self.role = role
        self.health = health
        self.skills = skills if skills is not None else {}
        self.status = "active"
        self.experience = 0

    def take_damage(self, amount):
        """Reduce crew member health.
        
        Args:
            amount: Damage amount to apply
        """
        self.health -= amount
        self.health = max(0, self.health)
        
        if self.health == 0:
            self.status = "incapacitated"

    def heal(self, amount):
        """Restore crew member health.
        
        Args:
            amount: Health amount to restore
        """
        if self.status != "incapacitated":
            self.health += amount
            self.health = min(100, self.health)

    def gain_experience(self, amount):
        """Increase experience points.
        
        Args:
            amount: Experience points to add
        """
        self.experience += amount
        
        # Level up skills based on experience
        if self.experience % 100 == 0:
            self._level_up()

    def _level_up(self):
        """Increase skill levels."""
        for skill in self.skills:
            self.skills[skill] = min(100, self.skills[skill] + 5)

    def perform_action(self, action_type):
        """Perform a role-specific action.
        
        Args:
            action_type: Type of action to perform
            
        Returns:
            Success probability based on skills
        """
        if self.status != "active":
            return 0.0
        
        skill_level = self.skills.get(action_type, 50)
        return skill_level / 100.0

    def get_status(self):
        """Get crew member status information.
        
        Returns:
            Dictionary with status information
        """
        return {
            "role": self.role,
            "health": self.health,
            "status": self.status,
            "skills": self.skills,
            "experience": self.experience
        }

    def __str__(self):
        """String representation of crew member.
        
        Returns:
            Formatted string with crew member info
        """
        return f"{self.role} - Health: {self.health}% - Status: {self.status}"
