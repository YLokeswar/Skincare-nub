"""
Skincare Hub - Model Training Script
Trains: SVM (skin type) + Logistic Regression (skin concern)
All features use 1-10 scale for direct slider mapping.
"""
import os, pickle
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

np.random.seed(42)

SKIN_FEATURES = ["Oiliness","Sensitivity","Hydration","BreakoutFreq","Redness","Pigmentation","Texture"]
CONCERN_FEATURES = ["Oiliness","Sensitivity","AcneScore","DarkSpots","FineLines"]

def _c(v): return int(np.clip(round(v),1,10))

def gen_skin_data(n=2000):
    recs=[]
    cfg={"Oily":[8,4,5,7,4,3,5],"Dry":[2,6,3,2,5,6,7],
         "Sensitive":[4,9,5,5,8,5,4],"Combination":[6,5,5,5,4,4,5],"Normal":[5,3,7,2,2,2,3]}
    for _ in range(n):
        t=np.random.choice(list(cfg.keys()))
        m=cfg[t]
        recs.append({f:_c(np.random.normal(m[i],1.3)) for i,f in enumerate(SKIN_FEATURES)}|{"SkinType":t})
    return pd.DataFrame(recs)

def gen_concern_data(n=2000):
    recs=[]
    cfg={"Acne":[8,5,8,3,2],"Pigmentation":[4,4,2,9,4],
         "Dryness":[2,6,2,3,5],"Aging":[3,4,2,5,9],"Redness":[4,9,3,3,3]}
    for _ in range(n):
        c=np.random.choice(list(cfg.keys()))
        m=cfg[c]
        recs.append({f:_c(np.random.normal(m[i],1.3)) for i,f in enumerate(CONCERN_FEATURES)}|{"Concern":c})
    return pd.DataFrame(recs)

def train_and_save(base_dir=None):
    if base_dir is None: base_dir=os.path.dirname(os.path.abspath(__file__))
    md=os.path.join(base_dir,"saved_models"); os.makedirs(md,exist_ok=True)

    # Skin Type SVM
    print("="*50+"\n  SKIN TYPE MODEL (SVM)\n"+"="*50)
    df1=gen_skin_data(2000); df1.to_csv(os.path.join(base_dir,"skin_data.csv"),index=False)
    X1=df1[SKIN_FEATURES]; y1=df1["SkinType"]
    sc1=StandardScaler(); X1s=sc1.fit_transform(X1)
    Xtr,Xte,ytr,yte=train_test_split(X1s,y1,test_size=0.2,stratify=y1,random_state=42)
    clf1=SVC(kernel="rbf",C=10,gamma="scale",random_state=42); clf1.fit(Xtr,ytr)
    print(f"  Train: {accuracy_score(ytr,clf1.predict(Xtr)):.4f}")
    print(f"  Test:  {accuracy_score(yte,clf1.predict(Xte)):.4f}")
    print(classification_report(yte,clf1.predict(Xte)))
    pickle.dump(clf1,open(os.path.join(md,"skin_type_model.pkl"),"wb"))
    pickle.dump(sc1,open(os.path.join(md,"skin_type_scaler.pkl"),"wb"))

    # Concern Logistic Regression
    print("="*50+"\n  CONCERN MODEL (Logistic Regression)\n"+"="*50)
    df2=gen_concern_data(2000); df2.to_csv(os.path.join(base_dir,"skin_concern.csv"),index=False)
    X2=df2[CONCERN_FEATURES]; y2=df2["Concern"]
    sc2=StandardScaler(); X2s=sc2.fit_transform(X2)
    Xtr2,Xte2,ytr2,yte2=train_test_split(X2s,y2,test_size=0.2,stratify=y2,random_state=42)
    clf2=LogisticRegression(max_iter=1000,C=5,random_state=42); clf2.fit(Xtr2,ytr2)
    print(f"  Train: {accuracy_score(ytr2,clf2.predict(Xtr2)):.4f}")
    print(f"  Test:  {accuracy_score(yte2,clf2.predict(Xte2)):.4f}")
    print(classification_report(yte2,clf2.predict(Xte2)))
    pickle.dump(clf2,open(os.path.join(md,"skin_concern_model.pkl"),"wb"))
    pickle.dump(sc2,open(os.path.join(md,"skin_concern_scaler.pkl"),"wb"))

    print("\n[OK] All models trained and saved!")

if __name__=="__main__":
    train_and_save()
