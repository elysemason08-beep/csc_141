import pygame


class Ship:
    """A class to manage the ship."""

    def __init__(self, ai_game):
        """Initialize the ship and set its starting position."""

        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        # Load the ship image.
        self.image = pygame.image.load(
            '12_a_ship_that_fires_bullets/images/ship.png'
        )

        self.rect = self.image.get_rect()

        # Position the ship on the left side.
        self.rect.midbottom = self.screen_rect.midbottom

        # Store a float for the ship's vertical position.
        self.x = float(self.rect.x)

        # Movement flags.
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """Move the ship up and down."""

        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed

        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        self.rect.x = self.x

    def blitme(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        """Center the ship vertically."""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)