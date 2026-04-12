from qiskit import QuantumCircuit
from qiskit.visualization import plot_histogram
from qiskit_aer import AerSimulator
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager

from qiskit_ibm_runtime import SamplerV2 as Sampler, QiskitRuntimeService

import sys
import matplotlib.pyplot as plt
#checks 
import qiskit
import qiskit_aer
import qiskit_ibm_runtime

print("Python:", sys.version.split()[0]) #3.12.3
print("qiskit :", qiskit.__version__) #2.3.1
print("qiskit_aer :", qiskit_aer.__version__) #0.17.2
print("qiskit_ibm_runtime :", qiskit_ibm_runtime.__version__) #0.46.1
#checks

#Bell circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
qc.measure_all()
qc.draw('mpl')
#plt.show() #Figure_1.png

QiskitRuntimeService.save_account(
    channel="ibm_quantum_platform", 
    token="your_token_here", 
    overwrite=True, 
    set_as_default=True)

service = QiskitRuntimeService(channel="ibm_quantum_platform")
backend = service.least_busy(operational=True, simulator=False, min_num_qubits=127)
print(backend.name)#ibm_fez

def run_and_count(circuit, backend, shots=1024):
    """
    Run the given quantum circuit on the specified backend and return the counts.
    Args:
        circuit (QuantumCircuit): The quantum circuit to be executed.
        backend: The backend on which to run the circuit.
        shots (int): The number of shots to execute the circuit.
    Returns:
        dict: A dictionary containing the counts of measurement outcomes.
    """
    pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
    isa_circuits = pm.run(circuit)
    sampler = Sampler(mode=backend)

    job = sampler.run(isa_circuits, shots=shots)
    result = job.result()
    counts = result[0].data.meas.get_counts()
    return counts
counts = run_and_count([qc], backend=backend, shots=1024)
plot_histogram(counts)
plt.show() #fwz_1.png

counts_sim = run_and_count([qc], backend=AerSimulator(), shots=1024)
plot_histogram(counts_sim)
plt.show() #fwz_2.png