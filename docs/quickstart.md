# Local speech on Windows

Community deployment of [Breeze TTS 2](https://github.com/breezeblue-ai/breeze-tts).
Read the [model license](../MODEL_LICENSE) before downloading. Use only authorized
reference voices. The Apache 2.0 source license does not cover model weights.

Install Git and an NVIDIA driver. For the accelerated path, prepare Ubuntu on WSL2
and a GPU with about 24 GB VRAM. Native eager mode is slower. The installer
downloads dependencies and model files and registers sign-in tasks. Run in PowerShell:

~~~powershell
git clone https://github.com/soonoi1/breeze-tts-local-windows.git
cd breeze-tts-local-windows
powershell -ExecutionPolicy Bypass -File .\deploy\windows\install.ps1 -Mode auto -TorchIndexUrl https://download.pytorch.org/whl/cu128 -HfEndpoint https://huggingface.co
Invoke-RestMethod http://127.0.0.1:9000/health
python .\examples\http_client.py --text "Hello from Breeze" --output .\outputs\hello.wav
~~~

New Windows tasks listen on loopback by default. Reinstalling replaces tasks.
Append `-AllowLan` only on trusted networks if other devices need access.
This binds all Windows interfaces and attempts to permit the private local subnet.
Existing rules remain. WSL listens on port 7860 on all interfaces internally.
Check mirrored networking separately. The API has no built-in authentication.

If startup is slow, check deployment status with `deploy/windows/health.ps1`.
Wait for warmup before starting another request. HTTP 409 indicates a busy worker.
Use `deploy/windows/stop.ps1` to stop tasks and `deploy/windows/start.ps1` to restart.
See the [streaming contract](architecture.md) for custom clients.
