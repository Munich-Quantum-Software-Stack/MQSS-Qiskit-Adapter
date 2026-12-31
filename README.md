<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Munich-Quantum-Software-Stack/MQSS-Qiskit-Adapter/develop/docs/img/mqss_logo_dark.svg">
    <img src="https://raw.githubusercontent.com/Munich-Quantum-Software-Stack/MQSS-Qiskit-Adapter/develop/docs/img/mqss_logo.svg" alt="MQSS logo" width="300">
  </picture>
</p>

# MQSS Qiskit Adapter

[![Documentation](https://img.shields.io/badge/Documentation-Read%20the%20Docs-blue)](https://munich-quantum-software-stack.github.io/MQSS-Interfaces/qiskit/index.html)
![PyPI - Version](https://img.shields.io/pypi/v/mqss-qiskit)
![PyPI - Python Version](https://img.shields.io/pypi/pyversions/mqss-qiskit)

This repository implements a Qiskit Adapter, which is able to send quantum jobs to LRZ's
infrastructure.

## Installation

To install the package, simply run

```bash
pip install mqss-qiskit
```

## Usage

MQSS Qiskit Adapter has support for most of the basic features that a Qiskit provider implement. For
all available features, see the detailed
[documentation](https://munich-quantum-software-stack.github.io/MQSS-Interfaces/qiskit/index.html).

```python
from mqss.qiskit_adapter import MQSSQiskitAdapter
from qiskit.circuit import QuantumCircuit

#Create a quantum circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
qc.measure_all()

# Get the desired backend
mqss_adapter = MQSSQiskitAdapter(token="<TOKEN>")
[backend] = mqss_adapter.backends(name="<BACKEND_NAME>")

# Submit the jobs
job = backend.run(qc, shots=100)

# Get the results
print(job.result().get_counts())

```

To get a token and see available backends visit [MQP](https://portal.quantum.lrz.de).

## Testing

The mocked tests replace the MQP REST API with an in-memory stand-in, so they need neither a token
nor network access. CI runs them on every pull request, on all supported Python and Qiskit versions:

```bash
uvx nox -s tests     # every supported Python
uvx nox -s qiskit    # every supported Qiskit release
```

The live tests run against the real MQSS service and need a token in `MQSS_TOKEN`:

```bash
MQSS_TOKEN=<TOKEN> uvx nox -s live
```

## Contributing

Feel free to open issues or submit pull requests to improve this project!
