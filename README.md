# NumPy · Array exercises

A collection of short Python examples for exploring how arrays store, select and transform data.

## Suggested reading order

1. [Array creation](Array/) — inspect shape, dimensions and data types.
2. [Indexing and slicing](IndexndSlice/) — compare selecting one element with selecting a range.
3. [Operations](operations/) — follow how an operation changes array values.
4. [Functions](functions/) — compare the input and output of each example.

## Environment

```bash
git clone https://github.com/HimanshuAhir23/NumPy.git
cd NumPy
python -m venv .venv
source .venv/bin/activate  # PowerShell: .venv\Scripts\Activate.ps1
python -m pip install numpy
```

## Try a small variation

```python
import numpy as np

values = np.arange(6).reshape(2, 3)
print(values[:, 1])       # [1 4]
print(values.sum(axis=0)) # [3 5 7]
```

Change the axis to 1 and predict how many values the sum will return.
