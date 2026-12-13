from main_11 import classify_with_regex
from main_13 import classify_with_bert
from main_14 import classify_with_llm
import pandas as pd

def classify(logs):
    labels = []
    
    for source, log_msg in logs:
        label = classify_log_message(source, log_msg)
        labels.append(label)
    return labels

def classify_log_message(source, log_message):
    if source == "":
        label = classify_with_llm(log_message)
    else:
        label = classify_with_regex(log_message)
        if label is None:
            label = classify_with_bert(log_message)
        return label
    
def classify_csv(input_file):
    df = pd.read_csv(input_file)
    df["target_label"] = classify(list(zip(df["source"], df["log_message"])))
    output_file = "resources/output.csv"
    df.to_csv(output_file, index=False)
    
if __name__ == "__main__":
    classify_csv("resources/test.csv")
    #logs = [
        ##("",""),
        ##("",""),
        ##("",""),
        ##("",""),
        ##("","")
    ###]
    
#classified_logs = classify(logs)
#print(classified_logs)