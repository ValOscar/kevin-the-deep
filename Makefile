MODEL = qwen2.5:3b-instruct

ollama:
	ollama pull $(MODEL)
	ollama serve

server:
	PYTHONPATH=src uvicorn server.server:app --host 0.0.0.0 --port 8001 --reload

ui:
	cd src/ui && chainlit run app.py --port 8501
