# mini-rag-app

## Install Python with Miniconda

1. Download the Miniconda installer for your operating system from the
   [official download page](https://www.anaconda.com/download/success).
2. Run the installer and follow the prompts. On Windows, open **Anaconda
   Prompt** when installation is complete.
3. Create and activate a Python environment:

   ```bash
   conda create -n mini-rag python=3.11 -y
   conda activate mini-rag
   ```

4. Confirm Python is available:

   ```bash
   python --version
   ```

5. From the project folder, install pip and the project dependencies:

   ```bash
   conda install pip -y
   python -m pip install -r requirements.txt
   ```

6. Create your local environment file and add your OpenAI API key:

   ```bash
   cp .env.example .env
   ```

   Edit `.env` and replace the placeholder value for `OPENAI_API_KEY`.

Use `conda activate mini-rag` whenever you start working on the project.

