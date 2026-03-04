# Quantum Algorithm Project

A implementation of quantum algorithms using Qiskit, including 4-bit adder circuit simulations with and without noise modeling.

## Project Files

- `4bit_Adder_noNoise.py` - Quantum 4-bit adder circuit without noise
- `4bit_Adder_withNoise.py` - Quantum 4-bit adder circuit with realistic noise simulation
- `drawing_and_data/` - Circuit visualization and data analysis utilities

## Setup Instructions

### Step 1: Install Python 3.10 or Higher

Download from [python.org](https://www.python.org/downloads/)

### Step 2: Create Virtual Environment

```bash
python -m venv qenv
```

**PowerShell users** (optional):
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Activate the environment:
```bash
# Windows (CMD)
qenv\Scripts\activate

# Windows (PowerShell)
.\qenv\Scripts\activate

# Linux/macOS
source qenv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install qiskit qiskit-aer matplotlib pylatexenc
```

### Step 4: Run the Program

```bash
python 4bit_Adder_noNoise.py
# or
python 4bit_Adder_withNoise.py
```

## Requirements

- Python >= 3.10
- Qiskit
- Qiskit Aer
- Matplotlib
- PyLaTeX Encoding
