import importlib
joblib = importlib.import_module("joblib")
SentenceTransformer = importlib.import_module("sentence_transformers").SentenceTransformer

transformers_model = SentenceTransformer('all-MiniLLM-L6-v2')
classifier_model = joblib.load('models/log_classifier.joblib')

def classify_with_bert(log_message):
    message_embedding = transformers_model.encode(log_message)
    predicted_class = classifier_model.predict([message_embedding])[0]
    return predicted_class

if __name__ == "__main__":
    logs = [
        "",
        "",
        "",
        "",
        ""
    ]
    
    for log in logs:
        label = classify_with_bert(log)
        print(log, "-->", label)