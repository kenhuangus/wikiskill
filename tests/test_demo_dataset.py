"""Guard for issue #2: the demo prompt must never carry the gold answer."""
import re

import pytest

from wikiskill.datasets import make_demo_dataset


@pytest.mark.parametrize("seed", [0, 1, 2])
def test_demo_inputs_do_not_leak_answers(seed):
    ds = make_demo_dataset(seed=seed)
    for t in ds.train + ds.val + ds.test:
        assert "expected=" not in t.x
        numbers = re.findall(r"-?\d+(?:\.\d+)?", t.x)
        assert t.y not in numbers, f"{t.id}: answer {t.y} appears in the prompt"
