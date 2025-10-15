import matplotlib.pyplot as plt
import numpy as np
import os
from PIL import Image

# Data
teams = ['Arsenal', 'Liverpool', 'Tottenham', 'Bournemouth', 'Man City', 'Palace', 'Chelsea', 
         'Everton', 'Sunderland', 'Man U', 'Newcastle', 'Brighton', 'Aston Villa', 'Fulham', 
         'Leeds United', 'Brentford', 'Forest', 'Burnley', 'West Ham', 'Wolves']
GF = [14, 13, 13, 11, 15, 9, 13, 9, 7, 9, 6, 10, 6, 8, 7, 9, 5, 7, 6, 5]
GA = [3, 9, 5, 8, 6, 5, 9, 7, 6, 11, 5, 10, 7, 11, 11, 12, 12, 15, 16, 14]
sizes = np.random.randint(100, 1000, size=len(teams))

# Base path to the logos
base_path = 'football-logos\\logos\\England - Premier League\\'

# Team logos dictionary
team_logos = {
    'Arsenal': 'Arsenal FC.png',
    'Liverpool': 'Liverpool FC.png',
    'Tottenham': 'Tottenham Hotspur.png',
    'Bournemouth': 'AFC Bournemouth.png',
    'Man City': 'Manchester City.png',
    'Palace': 'Crystal Palace.png',
    'Chelsea': 'Chelsea FC.png',
    'Everton': 'Everton FC.png',
    'Sunderland': 'Sunderland AFC.png',
    'Man U': 'Manchester United.png',
    'Newcastle': 'Newcastle United.png',
    'Brighton': 'Brighton & Hove Albion.png',
    'Aston Villa': 'Aston Villa.png',
    'Fulham': 'Fulham FC.png',
    'Leeds United': 'Leeds United.png',
    'Brentford': 'Brentford FC.png',
    'Forest': 'Nottingham Forest.png',
    'Burnley': 'Burnley FC.png',
    'West Ham': 'West Ham United.png',
    'Wolves': 'Wolverhampton Wanderers.png'
}

# Create the figure
plt.figure(figsize=(10, 6))

# Plot invisible scatter points for reference
plt.scatter(GF, GA, s=sizes, alpha=0, edgecolors="w", linewidth=1)

# Logo size in data coordinates (adjust this to make logos bigger/smaller)
LOGO_WIDTH = 0.5  # Width of logos
LOGO_HEIGHT = 0.7  # Height of logos

# Overlay the team logos
for i, team in enumerate(teams):
    img_path = os.path.join(base_path, team_logos[team])
    
    # Open the image
    img = Image.open(img_path)
    
    # Get original aspect ratio
    original_width, original_height = img.size
    aspect_ratio = original_width / original_height
    
    # Resize maintaining aspect ratio (target 50px height)
    target_height = 50
    target_width = int(target_height * aspect_ratio)
    img_resized = img.resize((target_width, target_height), Image.Resampling.LANCZOS)
    
    # Convert to array for matplotlib
    img_array = np.array(img_resized)
    
    # Calculate display dimensions maintaining aspect ratio
    if aspect_ratio > 1:  # Wider than tall
        display_width = LOGO_WIDTH
        display_height = LOGO_WIDTH / aspect_ratio
    else:  # Taller than wide
        display_height = LOGO_HEIGHT
        display_width = LOGO_HEIGHT * aspect_ratio
    
    # Place the logo at the data coordinates
    plt.imshow(img_array, 
               extent=[GF[i] - display_width/2, GF[i] + display_width/2, 
                      GA[i] - display_height/2, GA[i] + display_height/2], 
               aspect='auto', zorder=10)

# Labels and title
plt.xlabel('GF (2025)')
plt.ylabel('GA (2025)')
plt.title('GF vs GA for Teams in 2025')
plt.grid(True, alpha=0.3)

# Set axis limits to show full data range
plt.xlim(3, 17)
plt.ylim(2, 17)

plt.tight_layout()

# Show the plot
plt.show()