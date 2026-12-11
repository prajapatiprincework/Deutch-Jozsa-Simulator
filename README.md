# Deutsch–Jozsa Algorithm using Qiskit

A beginner-friendly Qiskit simulation of the **Deutsch–Jozsa algorithm** using three input qubits and one ancilla qubit.

The example oracle implements the balanced Boolean function:

\[
f(x_0,x_1,x_2)=x_0
\]

The circuit should measure `001` in Qiskit's displayed classical-bit order (`c2 c1 c0`), demonstrating that the function is **balanced**.

> This project uses Qiskit's `Statevector` simulator by default. It does not require Qiskit Aer, which is useful if Windows blocks Aer DLL files.

## Circuit overview

![Complete Deutsch–Jozsa circuit](assets/diagrams/00_complete_circuit.png)

## Algorithm stages

### 1. Initialize input register and ancilla

- Three input qubits are initialized to `|000⟩`.
- The ancilla starts in `|0⟩`.
- An X gate flips the ancilla to `|1⟩`.

```python
n = 3
qc = QuantumCircuit(n + 1, n)
qc.x(n)
```

![Initialization stage](assets/diagrams/01_initialization.png)

The state is:

\[
|\psi_0\rangle=|000\rangle|1\rangle
\]

### 2. Apply Hadamard gates

Hadamard gates are applied to all four qubits.

```python
for qubit in range(n + 1):
    qc.h(qubit)
```

The input register becomes an equal superposition of all eight possible inputs:

\[
H^{\otimes 3}|000\rangle
=\frac{1}{\sqrt{8}}\sum_{x=0}^{7}|x\rangle
\]

The ancilla becomes:

\[
H|1\rangle=|-\rangle
=\frac{|0\rangle-|1\rangle}{\sqrt{2}}
\]

![Hadamard stage](assets/diagrams/02_hadamard.png)

### 3. Oracle and Boolean function

The oracle implements the reversible transformation:

\[
U_f|x,y\rangle=|x,y\oplus f(x)\rangle
\]

For this project, choose:

\[
\boxed{f(x_0,x_1,x_2)=x_0}
\]

Truth table:

| Input `x0x1x2` | Output `f(x)` |
|---|---:|
| 000 | 0 |
| 001 | 0 |
| 010 | 0 |
| 011 | 0 |
| 100 | 1 |
| 101 | 1 |
| 110 | 1 |
| 111 | 1 |

There are four zero outputs and four one outputs, so this function is balanced.

The oracle is implemented with a CNOT gate:

```python
qc.cx(0, 3)
```

- Control: `q0` (first input qubit)
- Target: `q3` (ancilla qubit)

A CNOT performs:

\[
|a,b\rangle\rightarrow|a,a\oplus b\rangle
\]

Therefore the ancilla changes from `y` to `y XOR x0`, exactly as required by this oracle.

![Oracle stage](assets/diagrams/03_oracle.png)

#### Phase kickback

Because the ancilla is in `|−⟩`:

\[
X|-\rangle=-|-\rangle
\]

The oracle therefore acts on the input register as:

\[
U_f|x\rangle|-\rangle
=(-1)^{f(x)}|x\rangle|-\rangle
\]

This is called **phase kickback**. Inputs for which `f(x)=1` receive a minus sign in their amplitude.

### 4. Apply Hadamard gates again

Apply Hadamard gates to the three input qubits only. Do not apply another Hadamard to the ancilla.

```python
for qubit in range(n):
    qc.h(qubit)
```

The final Hadamard layer causes interference between the amplitudes. For `f(x)=x0`, the input register becomes `|001⟩` in Qiskit's displayed classical-bit order.

![Final Hadamard stage](assets/diagrams/04_final_hadamard.png)

### 5. Final measurement

Measure each input qubit into its corresponding classical bit:

```python
for qubit in range(n):
    qc.measure(qubit, qubit)
```

The ancilla is not measured.

![Measurement stage](assets/diagrams/05_measurement.png)

Expected ideal output for 1024 shots:

```text
Measurement results: {'001': 1024}
Conclusion: BALANCED function
```

**Why `001`?** Qiskit displays classical bits as `c2 c1 c0`. Since `q0` is measured into `c0`, the result appears as `001`.

## Installation

Python 3.10–3.13 is a practical choice for broad package compatibility. Use a supported Python version available on your computer.

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Create and activate a virtual environment (optional but recommended).

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, use Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

## Run the simulation

```bash
python deutsch_jozsa.py
```

The program:
1. Builds the quantum circuit.
2. Prints a text circuit diagram.
3. Simulates the circuit using Qiskit's `Statevector`.
4. Samples 1024 measurement shots.
5. Prints the measurement counts and classification.
6. Saves `circuit_diagram.txt` and `measurement_histogram.png`.

## Project structure

```text
deutsch-jozsa-qiskit/
├── deutsch_jozsa.py
├── requirements.txt
├── README.md
├── .gitignore
├── circuit_diagram.txt        # generated when the program runs
├── measurement_histogram.png  # generated when the program runs
└── assets/
    ├── diagrams/
    │   ├── 00_complete_circuit.png
    │   ├── 01_initialization.png
    │   ├── 02_hadamard.png
    │   ├── 03_oracle.png
    │   ├── 04_final_hadamard.png
    │   └── 05_measurement.png
    └── screenshots/
        ├── 01_circuit_initialization.png
        └── 02_hadamard_code.png
```

## Constant vs balanced

The Deutsch–Jozsa promise is that the function is either constant or balanced.

- **Constant:** `f(x)` has the same output for every input. The final input measurement is `000`.
- **Balanced:** `f(x)` outputs 0 for half of the inputs and 1 for the other half. The final input measurement is nonzero.

For this demonstration, the oracle is deliberately defined by us. In the original problem, the function is treated as a black box.

## Notes

- This is an ideal, noiseless statevector simulation.
- The `Statevector` simulation is part of Qiskit and does not need `qiskit-aer`.
- Measurement counts are sampled, so counts can vary in general. For this ideal circuit, the output probability of `001` is 1.
- The uploaded screenshots are included as reference images; the generated diagrams illustrate the full algorithm stages.

## References

- [Qiskit documentation](https://docs.quantum.ibm.com/)
- [Qiskit API documentation](https://docs.quantum.ibm.com/api/qiskit)
