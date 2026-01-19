# DroidRun Agent

This project contains agents built with `droidrun` to automate tasks on Android devices.

## Agents

- **people_connect.py**: Automates sending personalized LinkedIn connection requests to people (e.g., Product Managers at Google).

## Prerequisites

1.  **Python 3.10+**
2.  **ADB Setup**:
    - Ensure your Android device is connected via USB or Wireless Debugging.
    - Enable "Developer Options" and "USB Debugging" on your phone.
    - Run `adb devices` to verify connection.
3.  **Appium/DroidRun Server**: Ensure the DroidRun infrastructure is running if required (usually handled by the library/agent, make sure `droidrun` is installed).

## Installation

1.  Clone the repository.
2.  Create and activate a virtual environment:
    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # macOS/Linux
    source .venv/bin/activate
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

1.  Create a `.env` file in the root directory.
2.  Add your OpenRouter API key (and others if needed):
    ```env
    OPENROUTER_API_KEY=your_openrouter_api_key_here
    # GOOGLE_API_KEY=... (if used)
    ```

## Usage

To run the LinkedIn connection agent:

```bash
python people_connect.py
```

## Logic

The `people_connect.py` agent:
1.  Connects to the Android device.
2.  Uses an LLM (via OpenRouter) to guide the agent.
3.  Navigates LinkedIn to search for targets.
4.  Extracts info and sends personalized connection requests.
