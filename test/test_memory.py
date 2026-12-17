# ------------------------------------------------------------------------------
# Copyright 2024 Munich Quantum Software Stack Project
#
# Licensed under the Apache License, Version 2.0 with LLVM Exceptions (the
# "License"); you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# https://github.com/Munich-Quantum-Software-Stack/QDMI/blob/develop/LICENSE
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
# WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
# License for the specific language governing permissions and limitations under
# the License.
#
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
# ------------------------------------------------------------------------------

"""Offline tests for per-shot memory, as required by BackendSamplerV2."""

from datetime import datetime

import pytest
from mqss_client import ResourceInfo, Result  # type: ignore

from mqss.qiskit_adapter import MQSSQiskitBackend

COUNTS = {"00": 3, "11": 2}


class FakeClient:
    """Returns fixed counts instead of contacting MQSS."""

    def submit_job(self, job_request):
        return "1"

    def wait_for_job_result(self, uuid, job_type):
        now = datetime.now()
        return Result(counts=COUNTS, timestamp_submitted=now, timestamp_scheduled=now)


@pytest.fixture
def fake_backend():
    """MQSS backend that does not need a token or network."""
    info = ResourceInfo(name="EQE1", qubits=2)
    return MQSSQiskitBackend(client=FakeClient(), name="EQE1", resource_info=info)


@pytest.mark.backend
def test_memory_from_counts(fake_backend, test_circuit):
    result = fake_backend.run(test_circuit, shots=5, memory=True).result()
    assert sorted(result.results[0].data.memory) == ["0x0"] * 3 + ["0x3"] * 2


@pytest.mark.backend
def test_no_memory_by_default(fake_backend, test_circuit):
    result = fake_backend.run(test_circuit, shots=5).result()
    assert not hasattr(result.results[0].data, "memory")


@pytest.mark.backend
def test_backend_sampler_v2(fake_backend, test_circuit):
    primitives = pytest.importorskip("qiskit.primitives")
    if not hasattr(primitives, "BackendSamplerV2"):
        pytest.skip("BackendSamplerV2 requires Qiskit >= 1.1")
    sampler = primitives.BackendSamplerV2(backend=fake_backend)
    pub_result = sampler.run([test_circuit], shots=5).result()[0]
    assert pub_result.data.meas.get_counts() == COUNTS
