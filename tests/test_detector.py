from formkit.detector import FormField


def test_form_field_dataclass():
    f = FormField("Name", "John", "text", 0.95, (10, 20, 200, 40))
    assert f.label == "Name"
    assert f.confidence == 0.95
