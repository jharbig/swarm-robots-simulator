import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Parameters
n_robots = 5
initial_positions = np.linspace(0, 4, n_robots)  # Starting linearly spaced
positions = initial_positions.copy()
velocities = np.zeros(n_robots)
max_velocity = 0.2

# PID parameters
Kp = 0.5
Ki = 0.1
Kd = 0.05
integral = np.zeros(n_robots)
previous_error = np.zeros(n_robots)

# PSO parameters
personal_best_position = initial_positions.copy()
personal_best_score = np.full(n_robots, np.inf)
global_best_position = initial_positions[np.argmin(personal_best_score)]
global_best_score = np.inf

# Weight parameters for PSO velocity update
w = 0.5  # Inertia weight
c1 = 0.8  # Cognitive weight
c2 = 0.9  # Social weight


def desired_position(index, t):
    """Dynamic desired position for each robot to demonstrate more complex behavior."""
    return index * 1.0 + np.sin(t + index)


def evaluate_position(position, index, t):
    """Evaluation function for optimization."""
    target_pos = desired_position(index, t)
    return np.abs(target_pos - position)  # Simple distance


def update_positions(dt, t):
    global integral, previous_error, positions, velocities, personal_best_position, personal_best_score, global_best_position, global_best_score
    errors = np.zeros(n_robots)

    for i in range(n_robots):
        current_pos = positions[i]
        target_pos = desired_position(i, t)
        errors[i] = target_pos - current_pos

        # Evaluate current position
        current_score = evaluate_position(current_pos, i, t)
        if current_score < personal_best_score[i]:
            personal_best_score[i] = current_score
            personal_best_position[i] = current_pos
            if current_score < global_best_score:
                global_best_score = current_score
                global_best_position = current_pos

    # PID calculations
    integral += errors * dt
    derivative = (errors - previous_error) / dt
    pid_signal = Kp * errors + Ki * integral + Kd * derivative

    # PSO velocity update
    r1, r2 = np.random.rand(2)
    velocities = w * velocities + c1 * r1 * (personal_best_position - positions) + c2 * r2 * (
            global_best_position - positions)
    control_signal = pid_signal + velocities  # Combine PID and PSO signals

    # Apply control signal with velocity limit
    velocities = np.clip(control_signal, -max_velocity, max_velocity)
    positions += velocities * dt
    previous_error = errors


# Plotting setup
fig, ax = plt.subplots()
ax.set_xlim(-2, 10)
ax.set_ylim(-2, 2)
robots, = plt.plot([], [], 'bo')  # Robots' current positions
desired_positions_plot, = plt.plot([], [], 'rx')  # Desired positions


def init():
    robots.set_data([], [])
    desired_positions_plot.set_data([], [])
    return robots, desired_positions_plot


def animate(frame):
    update_positions(0.1, frame * 0.1)
    robots.set_data(positions, np.zeros(n_robots))

    # Plot desired positions
    desired_x = [desired_position(i, frame * 0.1) for i in range(n_robots)]
    desired_positions_plot.set_data(desired_x, np.zeros(n_robots))
    return robots, desired_positions_plot


ani = FuncAnimation(fig, animate, frames=200, init_func=init, blit=True, interval=50)
plt.show()
