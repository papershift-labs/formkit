# formkit

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Detect and extract form fields from scanned documents and PDFs.

## Installation

```
pip install .
```

## Usage

```python
from formkit import FormDetector

detector = FormDetector("application_form.pdf")
fields = detector.detect_fields()

for field in fields:
    print(f"{field.label}: {field.value} (confidence: {field.confidence:.2f})")
```

## Features

* **Field detection** from both native PDF forms and scanned images
* **Label-value pairing** using spatial proximity analysis
* **Checkbox and radio button** state detection
* **Signature region** identification
* **Export** to JSON or flat dict

## Testing

```
pytest tests/
```

Developed by [Papershift Labs](https://papershiftlabs.com)
