from qiskit import QuantumCircuit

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
qc = QuantumCircuit(13, 5)

a_q = list(range(0, 4))
b_q = list(range(4, 8))
c_q = list(range(8, 13))

for i in range(n):
    carry(qc, c_q[i], a_q[i], b_q[i], c_q[i+1])
qc.barrier()

qc.cx(a_q[n-1], b_q[n-1])
sum_gate(qc, c_q[n-1], a_q[n-1], b_q[n-1])
qc.barrier()

for i in reversed(range(n-1)):
    uncarry(qc, c_q[i], a_q[i], b_q[i], c_q[i+1])
    sum_gate(qc, c_q[i], a_q[i], b_q[i])

print("\n--- ВИЗУАЛИЗАЦИЯ НА КВАНТОВИЯ СУМАТОР (TEXT MODE) ---\n")
print(qc.draw(output='text'))

qc_carry = QuantumCircuit(4) # cin, a, b, cout
carry(qc_carry, 0, 1, 2, 3)
print("Carry Gate:")
print(qc_carry.draw(output='text'))

qc_sum = QuantumCircuit(3) # cin, a, b
sum_gate(qc_sum, 0, 1, 2)
print("\nSum Gate:")
print(qc_sum.draw(output='text'))

qc_uncarry = QuantumCircuit(4) # cin, a, b, cout
uncarry(qc_uncarry, 0, 1, 2, 3)
print("\nUncarry Gate:")
print(qc_uncarry.draw(output='text'))