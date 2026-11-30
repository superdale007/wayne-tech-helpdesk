# Setup Guide: Getting Your Computer Ready

This guide gets your computer ready to run the Wayne Tech helpdesk lab. Do this once. After that, the steps in the [README](README.md) start the lab.

The steps here are written for Windows, because that is the most common setup. Mac and Linux notes are at the end.

## Requirements

### What the lab needs

| Item | Minimum | Recommended | Why |
|---|---|---|---|
| Memory (RAM) | 16 GB | 32 GB or more | The AI model, the database and Docker all share it |
| Free disk space | 25 GB | 40 GB | The Ollama container image is about 8.5 GB, the AI models are about 5 GB, and the other containers are about 2 GB |
| Graphics card (GPU) | None (runs on the CPU, but slowly) | NVIDIA GPU with 8 GB or more of video memory | Makes answers come back in seconds instead of minutes |
| Internet | Needed for the first start | | Downloads the container images and the AI models |
| Software | Docker Desktop (Windows or Mac) or Docker Engine with Compose (Linux), and Git | | Runs all five parts of the lab |

The minimum and recommended numbers for memory and GPU are our guidance for this lab, not official numbers from Docker or Ollama. The disk numbers come from measuring the lab's own downloads. The lab uses the `llama3.1:8b` model, which is a 4.9 GB download from Ollama.

Example: the lab was tested on a Windows 11 machine with an NVIDIA GeForce RTX 3060 (12 GB) and 128 GB of RAM.

### What Docker Desktop needs on Windows

These come from Docker's install guide for the WSL 2 backend:

- Windows 11 64-bit, version 23H2 (build 22631) or higher, or Windows 10 64-bit version 22H2 (build 19045). Check Docker's guide for which editions are supported.
- WSL version 2.1.5 or later
- A 64-bit processor with Second Level Address Translation (SLAT)
- At least 8 GB of system RAM (Docker's own minimum. The lab needs more, see above.)
- Hardware virtualization turned on in your BIOS or UEFI settings

Source: https://docs.docker.com/desktop/setup/install/windows-install/

## Step 1: Check WSL

WSL (Windows Subsystem for Linux) is the engine Docker Desktop runs on. Think of it as a small Linux computer living inside Windows.

Open PowerShell and run:

```
wsl --version
```

- If you see version details (like "WSL version: 2.x.x"), you are good. Move to Step 2.
- If you do not see version details, open PowerShell as Administrator and run `wsl --update` (or `wsl --install` if WSL is not installed at all). Windows may ask you to restart.

## Step 2: Install Docker Desktop

1. Go to https://docs.docker.com/desktop/setup/install/windows-install/ and download **Docker Desktop for Windows - x86_64**. The file is named `Docker Desktop Installer.exe`.
2. Double-click the installer.
3. When it asks which backend to use, pick **Use WSL 2 instead of Hyper-V**.
4. Follow the rest of the wizard, then click **Close** when it finishes. Windows may ask you to restart.
5. Docker Desktop does not start by itself after install. Open the Start menu, search for **Docker Desktop**, and open it.
6. Accept the Docker Subscription Service Agreement.

Check that it works. In PowerShell, run:

```
docker --version
docker compose version
```

Both commands should print a version number.

## Step 3: Check that Docker can use your NVIDIA GPU (optional)

Skip this step if you do not have an NVIDIA graphics card. The lab still runs on the CPU.

Docker Desktop on Windows can hand your NVIDIA GPU to containers when it uses the WSL 2 backend. You need an up-to-date NVIDIA driver. Get it from NVIDIA's driver download page.

Run Docker's GPU test in PowerShell:

```
docker run --rm -it --gpus=all nvcr.io/nvidia/k8s/cuda-sample:nbody nbody -gpu -benchmark
```

What the parts mean:
- `docker run` starts a container.
- `--rm` deletes the container when it finishes, so it does not pile up.
- `-it` connects the output to your screen.
- `--gpus=all` hands every GPU to the container.
- `nvcr.io/nvidia/k8s/cuda-sample:nbody` is a small NVIDIA test program.
- `nbody -gpu -benchmark` tells it to run a quick physics test on the GPU.

It worked if you see your graphics card's name and benchmark numbers, like this:

```
> Compute 8.6 CUDA device: [NVIDIA GeForce RTX 3060]
28672 bodies, total time for 10 iterations: 22.487 ms
= 365.581 billion interactions per second
```

Source: https://docs.docker.com/desktop/features/gpu/

## Step 4: Install Git

You need Git to download the lab. Get it from https://git-scm.com/install/ and accept the default options. Check it with:

```
git --version
```

## You are ready

Go back to the [README](README.md) and follow "Start the lab."

## Mac and Linux

- **Mac:** Install Docker Desktop for Mac from https://docs.docker.com/desktop/setup/install/mac-install/. The GPU file in this lab (`compose.gpu.yaml`) is for NVIDIA cards only, so on a Mac use the plain start command without it.
- **Linux:** Install Docker Engine and the Compose plugin from https://docs.docker.com/engine/install/. For an NVIDIA GPU, also install the NVIDIA Container Toolkit, as described in Ollama's Docker guide: https://docs.ollama.com/docker
