import pytest

from image_studio.backends.gimp import GimpBackend
from image_studio.core.capabilities import capability_report
from image_studio.errors import BackendUnavailableError, UnsupportedOperationError


def test_report_structure():
    rep = capability_report()
    assert rep["backends"]["pillow"]["available"] is True
    assert set(rep["backends"]) == {"pillow", "gimp"}
    assert rep["operations"]["filters"]["available"]
    assert any("painted procedurally" in s.lower() for s in rep["limitations"])
    assert rep["operations"]["procedural_painting"]["available"]
    assert "generative_image" not in rep["operations"]


def test_gimp_missing_is_reported(settings, monkeypatch):
    settings.gimp_executable = "/nonexistent/gimp"
    b = GimpBackend()
    st = b.status()
    assert not st.available and st.how_to_enable
    with pytest.raises(BackendUnavailableError):
        b.run_job([{"op": "probe"}])


def test_gimp_filter_requires_backend(editor, doc, settings):
    settings.gimp_executable = "/nonexistent/gimp"
    lid = editor.list_layers(doc)["layers"][0]["id"]
    with pytest.raises(UnsupportedOperationError):
        editor.apply_filter(doc, lid, "gegl:gaussian-blur", {"std-dev-x": 2.0})


def test_backend_selection_errors(editor):
    from image_studio.errors import ValidationError
    with pytest.raises(ValidationError):
        editor.backend_for("filter", "krita")
