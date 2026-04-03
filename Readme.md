# Multi-Drone Disaster AI Search Simulation

An interactive AI-based simulation of multiple drones performing search and rescue operations in a disaster-affected area. The system visualizes how drones collaborate to locate victims efficiently using real-time movement and coverage tracking.

## Overview

In disaster scenarios, rapid search and rescue is critical. Multi-drone systems can significantly improve coverage and response time compared to traditional methods. This project simulates such a system using Python and Streamlit.

## Features

- Multi-drone simulation
- Real-time movement toward nearest victims
- Heatmap-based area coverage visualization
- Interactive controls (number of drones, victims, speed)
- Disaster zone representation
- Streamlit-based user interface
- Image-based rendering using map and drone icons

## Tech Stack

- Python
- Streamlit
- NumPy
- Matplotlib
- PIL (Python Imaging Library)

## Project Structure


MultiDrone-Disaster-AI-Search-Simulation/
│── app.py
│── requirements.txt
│── assets/
│ ├── map.png
│ ├── drone.jpg


## Installation

Clone the repository:


git clone https://github.com/ShreeDeepthi/MultiDrone-Disaster-AI-Search-Simulation.git

cd MultiDrone-Disaster-AI-Search-Simulation


Install dependencies:


pip install -r requirements.txt


## Running the Application


python -m streamlit run app.py


## Deployment

This application can be deployed using Streamlit Cloud or any platform that supports Python-based web applications.

## How It Works

1. Drones are initialized randomly across the simulation grid
2. Victims are placed randomly in the environment
3. Each drone calculates the nearest victim and moves toward it
4. A heatmap tracks the coverage of explored areas
5. Victims are removed once reached by drones

## Future Enhancements

- AI-based path optimization (A*, Reinforcement Learning)
- Integration with real-world maps
- Victim detection using computer vision
- Multi-agent coordination strategies

## Contributing

Contributions are welcome. Feel free to fork the repository and submit pull requests.

## License

This project is open-source and available under the MIT License.

