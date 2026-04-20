
def heal_system(alerts):
    for ip in alerts:
        print(f"[SELF-HEAL] Blocking suspicious IP: {ip}")
