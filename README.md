this is a simple python experiment testing how quantam entanglement works to create animated objects.
i used vs code text editor
i installed python extensions by microsoft and jupyter also by microsoft 
i also installed dependencies:
        Essential Python Core Dependencies
Before running pip install, always create a virtual environment for your project so your dependencies don't clash with other projects.

You can set one up by running this in your terminal inside your project folder:

Bash
python3 -m venv venv
source venv/bin/activate
Once your virtual environment is active, here are the base dependencies you should install depending on how "quantum" or "data-heavy" this project actually is:

For the Core Logic & Math
numpy: The gold standard for handling massive arrays and advanced mathematical operations.

Bash
pip install numpy
scipy: Built on NumPy, this is crucial for scientific and technical computing (optimization, linear algebra, etc.).

Bash
pip install scipy


Literal Quantum Computing
If you are actually looking to simulate quantum mechanics or quantum circuits for this project, you'll want to explore:

qiskit: IBM's open-source SDK for working with quantum computers at the level of pulses, circuits, and application modules.

Bash
pip install qiskit
For the Application Framework (If it has a UI/Web API)
fastapi & uvicorn: If Quantum Love is going to be a web app or an API that a frontend interacts with, FastAPI is incredibly fast, easy to learn, and automatically generates documentation for your code.

Bash
pip install fastapi uvicorn

How to Run It on Linux Ubuntu
Since you are running Ubuntu, the turtle module (which relies on tkinter) isn't always installed by default with Python. If you try to run the script and get an ImportError: No module named '_tkinter', you just need to install it via your system terminal.

Here is exactly how to lock it in and run it:

Install Tkinter (if you haven't already):
Open your terminal and run:

Bash
sudo apt update
sudo apt install python3-tk
Run your script:
Navigate to the folder where your file is saved (e.g., quantum_love.py) and run:

Bash
python3 quantum_love.py
