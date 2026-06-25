# 🔊 Setup Guide

Before using the `speak()` function, complete the following prerequisites.

---

# 📋 Prerequisites

## Step 1 — Install eSpeak NG

eSpeak NG is required for text-to-speech synthesis.

### 1. Download eSpeak NG

Visit the official GitHub releases page:

https://github.com/espeak-ng/espeak-ng/releases

### 2. Download the appropriate installer

From the **Assets** section, download the installer that matches your system:

- `espeak-ng-x64.msi` (Recommended for most users)
- `espeak-ng-x86.msi` (32-bit Windows)

### 3. Install

- Double-click the downloaded `.msi` file.
- Follow the installation wizard.
- Keep the default installation options.

The installer automatically:

- Installs eSpeak NG
- Adds it to your system **PATH**
- Installs the required voice/data files

---

# Step 2 — Install PortAudio

PortAudio is required for audio playback.

## Install vcpkg

Open **PowerShell** and run:

```bash
git clone https://github.com/Microsoft/vcpkg.git
```

Move into the directory:

```bash
cd vcpkg
```

Run the following commands one by one:

```bash
.\bootstrap-vcpkg.bat
.\vcpkg integrate install
```

> **Note**
>
> Before installing PortAudio, make sure **Visual Studio Build Tools** are installed with the **C++ Development Tools** workload.

## Install PortAudio

Inside the `vcpkg` directory:

```bash
.\vcpkg install portaudio:x64-windows
```

For a static library instead:

```bash
.\vcpkg install portaudio:x64-windows-static
```

If you're using a different architecture, replace `x64-windows` with your desired triplet (e.g. `x86-windows`).

---

# Step 3 — Enable GPU Acceleration (Optional)

> **Skip this section if you do not have an NVIDIA CUDA-supported GPU.**

If you want faster audio generation using CUDA, follow these steps.

## Check CUDA Support

```bash
python -c "import torch; print(torch.cuda.is_available(), torch.version.cuda, torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'No GPU')"
```

### Expected Results

- `False` → CPU-only PyTorch is installed.
- `True` + `CUDA version` → Everything is working.
- `True` + `None` → CUDA installation mismatch.

---

## Remove Existing PyTorch

If your installation is CPU-only or mismatched:

```bash
pip uninstall torch torchvision torchaudio -y
```

---

## Check Your CUDA Version

```bash
nvidia-smi
```

Look for the CUDA Version shown in the output.

---

## Install the Correct PyTorch Version

Example for **CUDA 12.4**:

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124
```

Replace `cu124` according to your CUDA version.

Examples:

| CUDA Version | Install URL |
|--------------|-------------|
| CUDA 12.1 | `cu121` |
| CUDA 12.4 | `cu124` |
| CUDA 12.6 | `cu126` |

---

## Verify CUDA Installation

```bash
python -c "import torch; print(torch.cuda.is_available(), torch.version.cuda, torch.cuda.get_device_name(0))"
```

If everything is configured correctly, it should print:

- `True`
- CUDA version
- Your GPU name

---

# ✅ Done!

After completing the steps above, you can simply import and use the `speak()` function from `Speak.py` in your own projects.

```python
from Speak import speak

speak("Hello World!")
```

---

## Notes

- Windows is the officially tested platform.
- GPU acceleration is optional.
- CPU mode works perfectly fine if you don't have an NVIDIA GPU.
