from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Дефиниране на логическите блокове
# =================================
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
# =================================
n = 4
sim = AerSimulator()

print(f"{'A':<3} + {'B':<3} | {'Quantum (Bin)':<13} | {'Dec':<3} | {'Status'}")
print("-" * 45)

for A in range(16):
    for B in range(16):
        # Дефиниране на кубити: 4 за A, 4 за B, 5 за carry
        # Общо 13 кубита и 5 класически бита.
        qc = QuantumCircuit(13, 5)
        
        a_q = list(range(0, 4))
        b_q = list(range(4, 8))
        c_q = list(range(8, 13))

        # Инициализация на входните числа
        for i in range(n):
            if (A >> i) & 1: qc.x(a_q[i])
            if (B >> i) & 1: qc.x(b_q[i])

        # СТЪПКА 1: Изчисляване на преносите (Carry chain)
        for i in range(n):
            carry(qc, c_q[i], a_q[i], b_q[i], c_q[i+1])

        # СТЪПКА 2: Последен бит сума
        qc.cx(a_q[n-1], b_q[n-1])
        sum_gate(qc, c_q[n-1], a_q[n-1], b_q[n-1])

        # СТЪПКА 3: Обратно изчисляване (Uncompute), за да извлечем сумите в B
        for i in reversed(range(n-1)):
            uncarry(qc, c_q[i], a_q[i], b_q[i], c_q[i+1])
            sum_gate(qc, c_q[i], a_q[i], b_q[i])

        # Измерване: Резултатът е в b[0]-b[3] и последното carry c[4]
        for i in range(n):
            qc.measure(b_q[i], i)
        qc.measure(c_q[4], 4)

        # Симулация
        job = sim.run(transpile(qc, sim), shots=1)
        result = job.result().get_counts()
        binary_res = list(result.keys())[0]
        
        q_dec = int(binary_res, 2)
        expected = A + B
        status = "PASS" if q_dec == expected else "FAIL"

        print(f"{A:<3} + {B:<3} | {binary_res:<13} | {q_dec:<3} | {status}")
