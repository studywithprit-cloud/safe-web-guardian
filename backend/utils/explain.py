from lime.lime_text import LimeTextExplainer

explainer = LimeTextExplainer(class_names=["REAL", "FAKE"])

def explain_prediction(model, text):
    def predict_proba(texts):
        return [model.predict(t)[1] for t in texts]

    explanation = explainer.explain_instance(
        text, predict_proba, num_features=5
    )
    return explanation.as_list()
