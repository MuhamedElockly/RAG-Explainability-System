"""Label grouping, cleaning, feature selection and scaling."""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder, StandardScaler


def group_labels_to_8_classes(label):
    label = str(label).strip()

    mapping = {
        # 1. (WEB_ATTACK)
        'SqlInjection': 'WEB_ATTACK',
        'CommandInjection': 'WEB_ATTACK',
        'Backdoor_Malware': 'WEB_ATTACK',
        'Uploading_Attack': 'WEB_ATTACK',
        'XSS': 'WEB_ATTACK',

        # 2.  (RECON)
        'Recon-PingSweep': 'RECON',
        'Recon-OSScan': 'RECON',
        'VulnerabilityScan': 'RECON',
        'Recon-PortScan': 'RECON',
        'Recon-HostDiscovery': 'RECON',

        # 3. (BRUTE_FORCE)
        'DictionaryBruteForce': 'BRUTE_FORCE',
        'BrowserHijacking': 'BRUTE_FORCE',

        # 4. (SPOOFING)
        'MITM-ArpSpoofing': 'SPOOFING',
        'DNS_Spoofing': 'SPOOFING',

        # 5. (DDOS)
        'DDoS-ACK_Fragmentation': 'DDOS',
        'DDoS-UDP_Flood': 'DDOS',
        'DDoS-SlowLoris': 'DDOS',
        'DDoS-ICMP_Flood': 'DDOS',
        'DDoS-RSTFINFlood': 'DDOS',
        'DDoS-PSHACK_Flood': 'DDOS',
        'DDoS-HTTP_Flood': 'DDOS',
        'DDoS-UDP_Fragmentation': 'DDOS',
        'DDoS-ICMP_Fragmentation': 'DDOS',
        'DDoS-TCP_Flood': 'DDOS',
        'DDoS-SYN_Flood': 'DDOS',
        'DDoS-SynonymousIP_Flood': 'DDOS',

        # 6. (DOS)
        'DoS-HTTP_Flood': 'DOS',
        'DoS-TCP_Flood': 'DOS',
        'DoS-SYN_Flood': 'DOS',
        'DoS-UDP_Flood': 'DOS',

        # 7. (MIRAI)
        'Mirai-greip_flood': 'MIRAI',
        'Mirai-greeth_flood': 'MIRAI',
        'Mirai-udpplain': 'MIRAI',

        # 8. (BENIGN)
        'BenignTraffic': 'BENIGN'
    }

    # An unknown name stops the run instead of being counted as benign traffic.
    if label not in mapping:
        raise ValueError(f"Unknown label: {label!r}")
    return mapping[label]


def preprocess_multiclass_paper(df, le=None):
    cols = {c.lower(): c for c in df.columns}
    target_col = cols['label'] if 'label' in cols else df.columns[-1]

    df[target_col] = df[target_col].apply(group_labels_to_8_classes)

    X = df.drop(columns=[target_col]).select_dtypes(include=["int64", "float64"])
    X = X.replace([np.inf, -np.inf], np.nan).fillna(0)
    X = X.loc[:, (X != X.iloc[0]).any()]

    y = df[target_col]

    if le is not None:
        y_encoded = le.transform(y)
    else:
        le = LabelEncoder()
        y_encoded = le.fit_transform(y)

    return X, y_encoded, le


def apply_feature_selection(X_train, y_train, X_val, X_test, feature_names, k=30):
    print(f"Currently proccessing feature selections using RandomForest...")

    rf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    rf.fit(X_train, y_train)
    importances = rf.feature_importances_
    indices = np.argsort(importances)[::-1]

    top_indices = list(indices[:k])
    selected_feature_names = [feature_names[i] for i in top_indices]

    top_indices = np.array(top_indices)

    X_train_sel = X_train[:, top_indices]
    X_val_sel = X_val[:, top_indices]
    X_test_sel = X_test[:, top_indices]

    print("\n" + "="*65)
    print(f"  {len(selected_feature_names)} Features was selected :")
    for i, name in enumerate(selected_feature_names, 1):
        idx_original = list(feature_names).index(name)
        print(f"{i:2d}. [READY] {name:<25} | Importance: {importances[idx_original]:.5f}")

    return X_train_sel, X_val_sel, X_test_sel, selected_feature_names


def apply_advanced_processing(X_train, y_train, X_val, y_val, X_test, y_test, le, k_features=30):
    if not isinstance(X_train, pd.DataFrame):
        X_train = pd.DataFrame(X_train)

    feature_names = X_train.columns.tolist()

    X_train_sel, X_val_sel, X_test_sel, selected_features = apply_feature_selection(
        X_train.values, y_train, X_val.values, X_test.values, feature_names, k=k_features
    )

    X_train_res=X_train_sel
    y_train_res=y_train

    scaler = StandardScaler()

    X_train_scaled = scaler.fit_transform(X_train_res.values if isinstance(X_train_res, pd.DataFrame) else X_train_res)

    X_val_scaled = scaler.transform(X_val_sel)
    X_test_scaled = scaler.transform(X_test_sel)

    # 4. (Reshaping)
    X_train_final = X_train_scaled[..., np.newaxis].astype('float32')
    X_val_final = X_val_scaled[..., np.newaxis].astype('float32')
    X_test_final = X_test_scaled[..., np.newaxis].astype('float32')

    y_train_final = y_train_res.astype('int32')
    y_val_final = y_val.astype('int32')
    y_test_final = y_test.astype('int32')

    print(f"Total Training Size : {len(y_train_final):,}")
    print(f"Final Classes Distribution : {np.bincount(y_train_final)}")

    return {
        'train': (X_train_final, y_train_final),
        'val': (X_val_final, y_val_final),
        'test': (X_test_final, y_test_final),
        'selected_features': selected_features,
        'scaler': scaler
    }
