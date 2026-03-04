from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

# 1. Функция за дефиниране на шумовия модел (коригирана)
def get_noise_model(prob_1qubit=0.005, prob_2qubit=0.01):
    noise_model = NoiseModel()
    
    # Дефиниране на грешките
    error_1 = depolarizing_error(prob_1qubit, 1)      # 1-кубитна (X)
    error_2 = depolarizing_error(prob_2qubit, 2)      # 2-кубитна (CX)
    error_3 = depolarizing_error(prob_2qubit * 1.5, 3) # 3-кубитна (CCX)

    # Прилагане към съответните инструкции
    noise_model.add_all_qubit_quantum_error(error_1, ['x'])
    noise_model.add_all_qubit_quantum_error(error_2, ['cx'])
    noise_model.add_all_qubit_quantum_error(error_3, ['ccx'])
    
    return noise_model

# 2. Логически елементи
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

# 3. Конфигурация на симулацията
n = 4
shots = 100  # Брой измервания за всяка комбинация
noise_model = get_noise_model()
sim = AerSimulator(noise_model=noise_model)

print(f"{'A':<3} + {'B':<3} | {'Quantum (Bin)':<13} | {'Dec':<3} | {'Status'} | {'Confidence'}")
print("-" * 65)

# 4. Итериране през всички 256 комбинации
for A in range(16):
    for B in range(16):
        # Създаване на схема: 13 кубита, 5 класически бита
        qc = QuantumCircuit(13, 5)
        a_q = list(range(0, 4))
        b_q = list(range(4, 8))
        c_q = list(range(8, 13))

        # Инициализация (X-врати за битовете, които са 1)
        for i in range(n):
            if (A >> i) & 1: qc.x(a_q[i])
            if (B >> i) & 1: qc.x(b_q[i])

        # Алгоритъм (Carry -> Sum -> Uncarry)
        for i in range(n):
            carry(qc, c_q[i], a_q[i], b_q[i], c_q[i+1])

        qc.cx(a_q[n-1], b_q[n-1])
        sum_gate(qc, c_q[n-1], a_q[n-1], b_q[n-1])

        for i in reversed(range(n-1)):
            uncarry(qc, c_q[i], a_q[i], b_q[i], c_q[i+1])
            sum_gate(qc, c_q[i], a_q[i], b_q[i])

        # Измерване
        for i in range(n):
            qc.measure(b_q[i], i)
        qc.measure(c_q[4], 4)

        # Изпълнение
        t_qc = transpile(qc, sim)
        job = sim.run(t_qc, shots=shots)
        counts = job.result().get_counts()
        
        # Намиране на най-честия резултат (статистическа мода)
        binary_res = max(counts, key=counts.get)
        accuracy = (counts.get(binary_res, 0) / shots) * 100
        
        q_dec = int(binary_res, 2)
        expected = A + B
        status = "PASS" if q_dec == expected else "FAIL"

        # Печат на резултата
        print(f"{A:<3} + {B:<3} | {binary_res:<13} | {q_dec:<3} | {status:<6} | {accuracy:>3.0f}%")