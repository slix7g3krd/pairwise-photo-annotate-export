import pytest
import mobile.annotate as mod

CASES = [
    ("ann_image_space", (1,)),
    ("ann_mask_native", (1,)),
    ("ann_stroke_atomic", (1,)),
    ("ann_rotate_transform", (1,)),
    ("ann_save_copy", (1,)),
    ("ann_export_canvas", (1,)),
    ("load_annotate", (1,)),
    ("build_annotate", (1,)),
    ("render_annotate", (1,)),
    ("validate_annotate", (1,)),
    ("metrics_annotate", (1,)),
    ("audit_annotate", (1,)),
    ("fallback_annotate", (1,)),
    ("determinism_annotate", (1,)),
    ("replay_annotate", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
