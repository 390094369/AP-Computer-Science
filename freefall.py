import math

# Problem 2.33: Juggler throws a bowling pin upward
v0_pin = 8.20  # m/s
g = 9.80       # m/s^2

# Time to reach max height: t = v0 / g
t_up_pin = v0_pin / g
# Total time in air = 2 * t_up
total_time_pin = 2 * t_up_pin

# Problem 2.34: Putty thrown toward ceiling
v0_putty = 9.50  # m/s
h_ceiling = 3.60 # m

# Use kinematic equation: v^2 = v0^2 - 2g(y)
# Solve for final velocity before impact
v_ceiling = math.sqrt(v0_putty**2 - 2 * g * h_ceiling)

# Use kinematic equation: y = v0*t - 0.5*g*t^2
# Solve for time using quadratic formula
a = -0.5 * g
b = v0_putty
c = -h_ceiling

discriminant = b**2 - 4*a*c
t_ceiling = (-b + math.sqrt(discriminant)) / (2*a)

# Problem 2.35: Tennis ball on Mars
g_mars = 0.379 * g
total_time_mars = 8.5  # s
t_up_mars = total_time_mars / 2

# Initial velocity: v = g * t
v0_mars = g_mars * t_up_mars

# Max height: h = v0^2 / (2 * g)
h_max_mars = v0_mars**2 / (2 * g_mars)

# Print results
print(f"2.33: Total time in air for bowling pin = {total_time_pin:.2f} s")
print(f"2.34: Speed before hitting ceiling = {v_ceiling:.2f} m/s")
print(f"2.34: Time to reach ceiling = {t_ceiling:.2f} s")
print(f"2.35: Max height on Mars = {h_max_mars:.2f} m")
print(f"2.35: Initial speed on Mars = {v0_mars:.2f} m/s")

