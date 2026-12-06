import pytest
import ai.taskqueue as mod

CASES = [
    ("tsq_slot_schedule", (1,)),
    ("tsq_fifo_order", (1,)),
    ("tsq_retry_dedupe", (1,)),
    ("tsq_cancel_compact", (1,)),
    ("tsq_server_state", (1,)),
    ("tsq_result_archive", (1,)),
    ("load_taskqueue", (1,)),
    ("build_taskqueue", (1,)),
    ("render_taskqueue", (1,)),
    ("validate_taskqueue", (1,)),
    ("metrics_taskqueue", (1,)),
    ("audit_taskqueue", (1,)),
    ("fallback_taskqueue", (1,)),
    ("determinism_taskqueue", (1,)),
    ("replay_taskqueue", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
