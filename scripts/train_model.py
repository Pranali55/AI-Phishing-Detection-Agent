from app.services.ml_service import train_model
if __name__=="__main__":
    train_model()
    print("Starter ML model trained: models/phishing_model.joblib")
