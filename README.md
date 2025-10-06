* PRE-REQUIREMENTS:
================
== STEP 1 :
=================================================================================================
First you need to install eSpeak Engine for your operating system

Go to the eSpeak NG GitHub Releases Page:
Open your web browser and navigate to the official eSpeak NG releases page:
https://github.com/espeak-ng/espeak-ng/releases

Download the Correct Installer:
Look for the latest release. In the "Assets" section for that release, you will find installer.
Download the one appropriate for your Windows system:

espeak-ng-*.msi (e.g., espeak-ng-x64.msi for 64-bit Windows, which is most
common, or espeak-ng-x86.msi for 32-bit Windows).

Run the Installer:
Once downloaded, double-click the .msi file to run the installation wizard.

Follow the on-screen prompts. You'll typically need to accept the license agreement and can usually keep the default installation options.

The installer should add eSpeak NG to your system's PATH, making it accessible from command line. It will also install the necessary data files.
* 
* 
*
=================================================================================================
== STEP 2:
=================================================================================================
The you need to install PORT AUDIO:

Using vcpkg (Recommended for C/C++ projects with Visual Studio or CMake):

Install vcpkg:

Open PowerShell.

git clone https://github.com/Microsoft/vcpkg.git

THEN RUN THE FOLLOWING LINES ONE-BY-ONE IN THE TERMINAL TO INSTALL:
- cd vcpkg
- .\bootstrap-vcpkg.bat
- .\vcpkg integrate install


(to integrate with Visual Studio/MSBuild and make it available for CMake)
# NOTE: IT NEEDED TO INSTALL Visual Studio Build Tools: with 'C++ Development Tools' before next step.

Install PortAudio:
In your vcpkg directory (using PowerShell or Command Prompt):

.\vcpkg install portaudio:x64-windows   # For 64-bit dynamic library

# Or for static library:
# .\vcpkg install portaudio:x64-windows-static

# Replace x64-windows with your target triplet if different (e.g., x86-windows)
* 
* 
*
=================================================================================================
== STEP 3:
=================================================================================================

###### SKIP THIS STEP IF YOU DON"T HAVE GPU or CUDA supported GPU ######
# ONLY IF YOU WANT TO USE GPU TO GENERATE AUDIO DO THIS:

# Run this line in the terminal to check the cuda support in your environment :
- python -c "import torch; print(torch.cuda.is_available(), torch.version.cuda, torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'No GPU')"

* If it prints False → PyTorch in your environment is CPU-only.
* If True but CUDA version is None → mismatch.


*first uninstall the torch if you already have incase you have cpu only or mismatched CUDA:
- pip uninstall torch torchvision torchaudio -y

check your CUDA version : 
run this:
- nvidia-smi

* and reinstall it like this
run this:
- pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124
                                                                                          |
                                                                    change this based on your cuda version example:
                                                        here 'cu124' = CUDA 12.4, supported by RTX 4050 and any CUDA VERSION = 12.4+ also. 
                                                                    If you want CUDA 12.1, replace 'cu124' with 'cu121'.

# run this line to verify CUDA in the package: 
- python -c "import torch; print(torch.cuda.is_available(), torch.version.cuda, torch.cuda.get_device_name(0))"
==========================================================================================================================================================================================
* 
* 
*
**NOW YOU CAN USE THE 'speak()' FUNCTION FROM THE 'Speak.py' PYTHON FILE AND USE IT IN YOUR PROJECTS**