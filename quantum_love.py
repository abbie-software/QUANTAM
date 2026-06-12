import turtle
import math

# --- Window Setup ---
screen = turtle.Screen()
screen.setup(width=950, height=950)
screen.bgcolor("black")
screen.title("Quantum Love: Infinity")
turtle.tracer(0) # Smooth custom rendering frame-by-frame

t = turtle.Turtle()
t.speed(0)
t.width(1) # Silk-thin lines for the flowing effect
t.hideturtle()

# --- Physics & Vortex Variables ---
num_rings = 40      # High ring density creates the deep fluid texture
master_time = 0.0
base_scale = 12.0       # Medium starting size
rot_z = 0.0             # Clockwise rotation angle

# --- The Oceanic Sinking Loop ---
def draw_sinking_heart():
    global master_time, rot_z
    
    t.clear() 
    
    # Gentle, slow-motion breathing pulse
    pulse = 1.0 + 0.03 * math.sin(master_time * 0.5)
    
    for i in range(num_rings):
        # 1. Hypnotic Sinking Math:
        # Instead of static rings, each ring's size is tied to 'master_time'.
        # This forces the lines to continuously move inward and disappear into the core.
        offset = (i / num_rings - master_time * 0.2) % 1.0
        
        # Scale collapses inward (from 1.0 down to 0.0)
        current_scale = base_scale * pulse * offset
        
        # 2. Velvet Red Deepening Palette
        # Lines get darker and deeper as they sink toward the center (offset gets smaller)
        red_val = 0.3 + (0.7 * offset)
        t.pencolor((red_val, 0.0, 0.0))
        
        t.penup()
        
        # 3. Pure Heart Pathing (Step of 4 for liquid smoothness)
        for angle in range(0, 361, 4): 
            rad = math.radians(angle)
            
            # Pure parametric heart equations (No 3D distortion)
            x_heart = 16 * (math.sin(rad) ** 3) * current_scale
            y_heart = (13 * math.cos(rad) - 5 * math.cos(2*rad) - 2 * math.cos(3*rad) - math.cos(4*rad)) * current_scale
            
            # Add a subtle fluid wave to the lines so it feels like water currents
            wave = 2 * math.sin(angle * 0.1 + master_time * 2)
            x_heart += wave
            y_heart += wave

            # 4. Strict 2D Clockwise Rotation Matrix
            # This rotates the entire vector map perfectly without altering the heart shape
            screen_x = x_heart * math.cos(rot_z) - y_heart * math.sin(rot_z)
            screen_y = x_heart * math.sin(rot_z) + y_heart * math.cos(rot_z)
            
            t.goto(screen_x, screen_y)
            t.pendown()
            
    screen.update() 
    
    # 5. Smooth, Romantic Timing
    master_time += 0.015
    
    # Continuous, perfectly steady clockwise spin
    rot_z -= 0.004 
    
    # Keep the animation looping smoothly
    screen.ontimer(draw_sinking_heart, 25)

# Begin the loop
screen.listen()
draw_sinking_heart()
turtle.done()