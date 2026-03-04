from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Дефиниране на шумовия модел
def get_noise_model(prob_1qubit=0.005, prob_2qubit=0.01):
    noise_model = NoiseModel()
    
    error_1 = depolarizing_error(prob_1qubit, 1)      # 0.5% за 1 qbit
    error_2 = depolarizing_error(prob_2qubit, 2)      # 1% за 2 qbit (CX)
    error_3 = depolarizing_error(prob_2qubit * 1.5, 3) # 1.5% за 3 qbit (CCX)

    noise_model.add_all_qubit_quantum_error(error_1, ['x'])
    noise_model.add_all_qubit_quantum_error(error_2, ['cx'])
    noise_model.add_all_qubit_quantum_error(error_3, ['ccx'])
    
    return noise_model

def carry(qc, cin, a, b, cout):
    qc.ccx(a, b, cout)
    qc.cx(a, b)
    qc.ccx(b, cin, cout)

def uncarry(qc, cin, a, b, cout):
    qc.ccx(b, cin, cout)
    qc.cx(a, b)
    qc.ccx(a, b, cout)

def sum_gate(qc, cin, a, b):
    qc.cx(cin, b)
    qc.cx(a, b)

n = 4
A, B = 15, 15  # Вход
qc = QuantumCircuit(13, 5)

a_q = list(range(0, 4))
b_q = list(range(4, 8))
c_q = list(range(8, 13))

for i in range(n):
    if (A >> i) & 1: qc.x(a_q[i])
    if (B >> i) & 1: qc.x(b_q[i])

qc.barrier(label="Input Setup")

for i in range(n):
    carry(qc, c_q[i], a_q[i], b_q[i], c_q[i+1])

qc.cx(a_q[n-1], b_q[n-1])
sum_gate(qc, c_q[n-1], a_q[n-1], b_q[n-1])

for i in reversed(range(n-1)):
    uncarry(qc, c_q[i], a_q[i], b_q[i], c_q[i+1])
    sum_gate(qc, c_q[i], a_q[i], b_q[i])

qc.barrier(label="Computation Done")

for i in range(n):
    qc.measure(b_q[i], i)
qc.measure(c_q[4], 4)

# Sim with noise
noise_model = get_noise_model()
sim = AerSimulator(noise_model=noise_model)

# more samples fo hist
shots = 1024 
t_qc = transpile(qc, sim)
result = sim.run(t_qc, shots=shots).result()
counts = result.get_counts()

print(f"Резултат за {A} + {B} = 30 (11110)")
print("Генериране на хистограма...")

# Настройка на стила и заглавието
fig = plot_histogram(counts, 
                     title=f"Разпределение на резултатите за 15 + 15 (1024 shots)\nВерният отговор '11110' (30) е доминиращ",
                     figsize=(12, 7),
                     color='midnightblue')

plt.tight_layout()
plt.show()