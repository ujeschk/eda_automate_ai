# EDA Automate AI

EDA Automate AI is a Python-based application that leverages a local Large Language Model (LLM) through Ollama and LangChain to perform Exploratory Data Analysis (EDA) on CSV datasets.

The project is fully containerized using Docker Compose, allowing it to run consistently across different Linux distributions without requiring a local Python environment.

---

## Features

* AI-assisted exploratory data analysis
* Local LLM inference using Ollama
* Dockerized deployment
* Easy setup with Docker Compose
* Sample dataset included

---

## Project Structure

```text
eda_automate_ai/
├── src/
│   └── my_agent.py
├── data/
│   └── sensex.csv
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Prerequisites

* Docker
* Docker Compose

---

## Clone the Repository

```bash
git clone https://github.com/<your-username>/eda_automate_ai.git

cd eda_automate_ai
```

---

## Build and Start

Build and start the containers:

```bash
docker compose up --build
```

---

## Download the LLM Model

The first time you run the project, download the Mistral model:

```bash
docker exec -it ollama ollama pull mistral
```

The model is stored in a Docker volume and does not need to be downloaded again.

---

## Running the Application

Once the model has been downloaded, restart the application if necessary:

```bash
docker compose up
```

---

## Technologies

* Python
* LangChain
* Ollama
* Docker
* Docker Compose
* Pandas
* Matplotlib

---

## License

This project is provided for educational and research purposes.

