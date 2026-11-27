from pathlib import Path
import joblib, pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from app.config import MODEL_PATH, ROOT

def train_model(dataset_path=None, output_path=None):
    dataset_path=Path(dataset_path or ROOT/"data/phishing_training.csv")
    output_path=Path(output_path or MODEL_PATH)
    df=pd.read_csv(dataset_path)
    model=Pipeline([("tfidf",TfidfVectorizer(ngram_range=(1,2),max_features=5000)),
                    ("clf",LogisticRegression(max_iter=1000,class_weight="balanced"))])
    model.fit(df["text"].astype(str),df["label"].astype(int))
    output_path.parent.mkdir(parents=True,exist_ok=True)
    joblib.dump(model,output_path)
    return model

class MLService:
    def __init__(self):
        self.model=joblib.load(MODEL_PATH) if MODEL_PATH.exists() else train_model()
    def predict_probability(self,text):
        probs=self.model.predict_proba([text])[0]
        classes=list(self.model.classes_)
        return float(probs[classes.index(1)])
