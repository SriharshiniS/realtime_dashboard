def send_alert(value, prediction):
    if value > 8 or prediction == 1:
        print(f"🚨 ALERT: Anomaly detected | value={value} | prediction={prediction}")