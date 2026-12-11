"""
Deutsch–Jozsa Algorithm — Qiskit simulation
3 input qubits + 1 ancilla
Oracle: f(x0, x1, x2) = x0 (balanced)

This version uses Qiskit's Statevector simulator, so qiskit-aer is NOT required.
"""

from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt
import numpy as np


def build_deutsch_jozsa_circuit():
    """Build the Deutsch–Jozsa circuit for f(x0,x1,x2) = x0."""
    n = 3
    qc = QuantumCircuit(n + 1, n)

    # 1. Initialize ancilla to |1>
    qc.x(n)

    # 2. Hadamard on all input qubits and the ancilla
    for qubit in range(n + 1):
        qc.h(qubit)

    qc.barrier()

    # 3. Oracle: f(x0,x1,x2) = x0
    # CNOT control=q0, target=ancilla q3
    qc.cx(0, n)

    qc.barrier()

    # 4. Final Hadamard on input register only
    for qubit in range(n):
        qc.h(qubit)

    qc.barrier()

    # 5. Measurement: q0->c0, q1->c1, q2->c2
    for qubit in range(n):
        qc.measure(qubit, qubit)

    return qc


def simulate_with_statevector(qc, shots=1024):
    """
    Simulate without Qiskit Aer.
    Statevector runs the circuit before measurement, then samples
    the three input-qubit probabilities.
    """
    n = 3
    # Remove final measurements to obtain the pre-measurement state.
    unitary_part = qc.remove_final_measurements(inplace=False)
    state = Statevector.from_instruction(unitary_part)

    # Qiskit qargs are listed in the order desired for output bits.
    # [2,1,0] produces displayed strings c2 c1 c0, matching get_counts().
    probabilities = state.probabilities(qargs=[2, 1, 0])

    rng = np.random.default_rng()
    samples = rng.choice(2**n, size=shots, p=probabilities)

    counts = {}
    for sample in samples:
        bitstring = format(int(sample), f"0{n}b")
        counts[bitstring] = counts.get(bitstring, 0) + 1

    return counts, probabilities


def main():
    qc = build_deutsch_jozsa_circuit()

    print("\nDEUTSCH–JOZSA QUANTUM CIRCUIT\n")
    print(qc.draw(output="text"))

    # Save a text circuit diagram; this does not require pylatexenc.
    with open("circuit_diagram.txt", "w", encoding="utf-8") as file:
        file.write(qc.draw(output="text"))

    counts, probabilities = simulate_with_statevector(qc, shots=1024)

    print("\nMeasurement results:", counts)
    print("Ideal probabilities:", probabilities)

    # Deutsch–Jozsa decision rule:
    # all-zero input result => constant; any nonzero result => balanced.
    observed = set(counts.keys())
    if observed == {"000"}:
        print("\nConclusion: CONSTANT function")
    else:
        print("\nConclusion: BALANCED function")

    plot_histogram(counts)
    plt.title("Deutsch–Jozsa measurement results")
    plt.tight_layout()
    plt.savefig("measurement_histogram.png", dpi=180)
    plt.show()


if __name__ == "__main__":
    main()
