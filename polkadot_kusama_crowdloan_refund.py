import requests, time

def crowdloan_refund():
    print("Polkadot/Kusama — Massive Crowdloan Refund Detected (> 50k DOT/KSM unlocked)")
    seen = set()
    while True:
        # Polkadot + Kusama crowdloan contribution contract
        for chain in ["polkadot", "kusama"]:
            url = f"https://{chain}.api.subscan.io/api/scan/events"
            payload = {"row": 30, "page": 0, "event_id": "Contributed"}
            r = requests.post(url, json=payload).json()

            for event in r.get("data", {}).get("events", []):
                h = event["extrinsic_hash"]
                if h in seen: continue

                # Look for refund or unlock events (negative contribution)
                if "refund" not in str(event).lower() and event.get("params"): continue
                amount = 0
                try:
                    params = eval(event["params"])
                    for p in params:
                        if "amount" in str(p):
                            amount = int(p["value"]) / 1e10
                except:
                    continue

                if amount >= 50_000:  # > 50k DOT or KSM refunded/unlocked
                    seen.add(h)
                    print(f"CROWDLOAN WHALE FREED\n"
                          f"{amount:,.0f} {chain.upper()} returned to contributor\n"
                          f"Parachain: {event.get('module_id')}:{event.get('event_id')}\n"
                          f"Tx: https://{chain}.subscan.io/extrinsic/{h}\n"
                          f"→ A failed or ended parachain just released a fortune\n"
                          f"→ This money is now free to ape the next auction\n"
                          f"{'-'*90}")
        time.sleep(12)

if __name__ == "__main__":
    crowdloan_refund()
