import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
import time
from PIL import Image

map_img = np.array(Image.open("assets/map.png"))
drone_icon = np.array(Image.open("assets/drone.jpg"))

st.set_page_config(page_title="Drone Simulation", layout="wide")
st.title("AI Multi-Drone Disaster Search Simulation")

with st.sidebar:
    st.header("Controls")
    num_drones = st.slider("Number of Drones", 1, 20, 5)
    num_victims = st.slider("Number of Victims", 1, 50, 10)
    speed = st.slider("Drone Speed", 0.01, 0.2, 0.08)
    steps = st.slider("Simulation Steps", 50, 300, 150)
    start = st.button("Start Simulation")

map_size = 20

frame_placeholder = st.empty()
col1, col2 = st.columns(2)

if start:
    drones = np.random.rand(num_drones, 2) * map_size
    victims = np.random.rand(num_victims, 2) * map_size
    coverage = np.zeros((map_size, map_size))

    for step in range(steps):
        fig, ax = plt.subplots(figsize=(6, 6))

        ax.imshow(map_img, extent=[0, map_size, 0, map_size], zorder=0)
        ax.set_xlim(0, map_size)
        ax.set_ylim(0, map_size)

        for i in range(len(drones)):
            if len(victims) > 0:
                distances = np.linalg.norm(victims - drones[i], axis=1)
                target = victims[np.argmin(distances)]
                direction = target - drones[i]
                drones[i] += direction * speed

                ax.plot(
                    [drones[i, 0], target[0]],
                    [drones[i, 1], target[1]],
                    linestyle="dashed",
                    alpha=0.3
                )

            circle = plt.Circle(
                (drones[i, 0], drones[i, 1]),
                1.5,
                fill=False,
                color="cyan",
                alpha=0.4
            )
            ax.add_patch(circle)

            size = 0.7
            ax.imshow(
                drone_icon,
                extent=[
                    drones[i, 0] - size,
                    drones[i, 0] + size,
                    drones[i, 1] - size,
                    drones[i, 1] + size
                ],
                zorder=2
            )

            x, y = int(drones[i][0]), int(drones[i][1])
            if x < map_size and y < map_size:
                coverage[y][x] += 1

        new_victims = []
        for v in victims:
            if not any(np.linalg.norm(d - v) < 0.6 for d in drones):
                new_victims.append(v)

        victims = np.array(new_victims) if new_victims else np.empty((0, 2))

        ax.imshow(
            coverage,
            cmap="hot",
            alpha=0.3,
            extent=[0, map_size, 0, map_size],
            zorder=1
        )

        if len(victims) > 0:
            ax.scatter(
                victims[:, 0],
                victims[:, 1],
                c="red",
                s=60,
                zorder=3
            )

        fire = plt.Circle((12, 14), 1, color="orange", alpha=0.5)
        ax.add_patch(fire)

        ax.set_title(f"Step {step} | Victims Left: {len(victims)}")

        with col1:
            st.metric("Victims Remaining", len(victims))
        with col2:
            st.metric("Coverage Score", int(np.sum(coverage)))

        frame_placeholder.pyplot(fig)

        plt.close(fig)
        time.sleep(0.05)