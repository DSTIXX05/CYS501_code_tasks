# CYS 501 Code Tasks

Python examples covering AES, DES, RC4, A5/2, RSA, and ECDSA.

> These programs are course demonstrations. Some simplified implementations, including A5/2 and RC4, are not suitable for production security.

## Prerequisites

- Python 3.10 or newer
- Git
- Internet access for installing dependencies

Check Python:

```bash
python --version
```

On some macOS and Linux systems, use `python3` instead of `python`.

## 1. Clone the repository

```bash
git clone https://github.com/DSTIXX05/CYS501_code_tasks.git
cd CYS501_code_tasks
```

## 2. Create a virtual environment

### Windows

Command Prompt:

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, allow scripts for your current session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

The terminal prompt will normally show `(.venv)` after activation.

## 3. Install dependencies

With the virtual environment activated:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 4. Run the examples

Use `python` on Windows or `python3` on macOS/Linux if needed:

```bash
python 1-aes_encryption.py
python 2-aes_decryption.py
python 3-des_implementation.py
python 4-rc4.py
python 5-a52.py
python 6-rsa.py
python 7-ecdsa.py
```

## Deactivate the virtual environment

```bash
deactivate
```

## Dependencies

- `pycryptodome`: AES and DES implementations
- `sympy`: Prime and modular-inverse operations used by RSA
- `cryptography`: ECDSA implementation

## Troubleshooting

### `ModuleNotFoundError`

Make sure the virtual environment is active and install the requirements:

```bash
python -m pip install -r requirements.txt
```

### Command not found: `python`

Try:

```bash
python3 --version
python3 -m pip install -r requirements.txt
python3 6-rsa.py
```

### PowerShell cannot activate the environment

Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### Verify the active interpreter

```bash
python -c "import sys; print(sys.executable)"
```
